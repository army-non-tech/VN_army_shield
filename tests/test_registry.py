"""Tests for registry loading, validation, offline lookup, and coverage matrix."""

from __future__ import annotations

import shutil
from pathlib import Path

import yaml

from vnarmy_shield.registry import (
    lookup_documents,
    render_coverage_matrix,
    validate_repository,
)


def _copy_minimal_registry(repo_root: Path, dst: Path) -> None:
    """Copy YAML registry, rules, and JSON schemas into an isolated temp repo."""
    for rel in ("registry", "rules"):
        shutil.copytree(repo_root / rel, dst / rel)
    if (repo_root / "knowledge" / "layers").is_dir():
        shutil.copytree(repo_root / "knowledge" / "layers", dst / "knowledge" / "layers")


def _load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def _write_yaml(path: Path, data: dict) -> None:
    with path.open("w", encoding="utf-8") as fh:
        yaml.safe_dump(data, fh, allow_unicode=True, sort_keys=False)


def test_validate_real_repository_passes(repo_root: Path) -> None:
    has_local_pdfs = any((repo_root / "corpus" / "raw").glob("*.pdf"))
    errors = validate_repository(repo_root, check_sha256=has_local_pdfs, check_adapters=True)
    assert errors == [], f"Unexpected validation errors: {errors}"


def test_validate_detects_unresolved_same_layer_overlap(
    repo_root: Path, tmp_path: Path
) -> None:
    _copy_minimal_registry(repo_root, tmp_path)
    docs_path = tmp_path / "registry" / "documents.yaml"
    data = _load_yaml(docs_path)

    canonical_docs = [
        d for d in data["documents"] if d.get("canonical") and d.get("primary_layer") == "security_regulations"
    ]
    assert len(canonical_docs) >= 2
    doc_a, doc_b = canonical_docs[0], canonical_docs[1]
    doc_a.setdefault("relations", []).append(
        {"type": "overlaps", "target_id": doc_b["id"], "note": "synthetic overlap"}
    )
    _write_yaml(docs_path, data)

    errors = validate_repository(tmp_path, check_sha256=False, check_adapters=False)
    assert any("overlaps" in err and doc_a["id"] in err and doc_b["id"] in err for err in errors)


def test_validate_detects_superseded_with_canonical_true(
    repo_root: Path, tmp_path: Path
) -> None:
    _copy_minimal_registry(repo_root, tmp_path)
    docs_path = tmp_path / "registry" / "documents.yaml"
    data = _load_yaml(docs_path)

    target_doc = next(d for d in data["documents"] if d.get("canonical"))
    target_doc["status"] = "superseded"
    target_doc["canonical"] = True
    _write_yaml(docs_path, data)

    errors = validate_repository(tmp_path, check_sha256=False, check_adapters=False)
    assert any("superseded" in err and "canonical=true" in err and target_doc["id"] in err for err in errors)


def test_validate_detects_missing_layer_coverage(
    repo_root: Path, tmp_path: Path
) -> None:
    _copy_minimal_registry(repo_root, tmp_path)
    docs_path = tmp_path / "registry" / "documents.yaml"
    data = _load_yaml(docs_path)

    for doc in data["documents"]:
        if doc.get("primary_layer") == "technical_infrastructure":
            doc["canonical"] = False
    _write_yaml(docs_path, data)

    errors = validate_repository(tmp_path, check_sha256=False, check_adapters=False)
    assert any("[coverage]" in err and "technical_infrastructure" in err for err in errors)


def test_lookup_documents_filters_by_layer_status_and_query(repo_root: Path) -> None:
    layer_docs = lookup_documents(repo_root, layer="data_governance")
    assert layer_docs
    assert all(
        doc.primary_layer == "data_governance" or "data_governance" in doc.cross_cutting_layers
        for doc in layer_docs
    )

    effective_docs = lookup_documents(repo_root, layer="security_regulations", status="effective")
    assert effective_docs
    assert all(doc.status == "effective" for doc in effective_docs)

    query_docs = lookup_documents(repo_root, query="117/2025")
    assert query_docs
    assert any("117/2025" in doc.number for doc in query_docs)

    no_match = lookup_documents(repo_root, query="khong-ton-tai-xyz-999999")
    assert no_match == []


def test_render_coverage_matrix_contains_all_three_layers(repo_root: Path) -> None:
    md = render_coverage_matrix(repo_root)
    assert "# Ma trận độ phủ văn bản pháp luật" in md
    for layer_id in ("technical_infrastructure", "data_governance", "security_regulations"):
        assert f"`{layer_id}`" in md
    assert "Đạt chuẩn" in md
    assert "vn-luat-117-2025" in md


def test_render_coverage_matrix_reports_gap_when_layer_uncovered(
    repo_root: Path, tmp_path: Path
) -> None:
    _copy_minimal_registry(repo_root, tmp_path)
    docs_path = tmp_path / "registry" / "documents.yaml"
    data = _load_yaml(docs_path)
    for doc in data["documents"]:
        if doc.get("primary_layer") == "data_governance":
            doc["canonical"] = False
    _write_yaml(docs_path, data)

    md = render_coverage_matrix(tmp_path)
    assert "Thiếu văn bản chuẩn" in md
    assert "data_governance" in md


def test_sync_raw_corpus_registers_new_pdf_and_sorts_catalog(
    repo_root: Path, tmp_path: Path
) -> None:
    from vnarmy_shield.corpus_sync import sync_raw_corpus

    _copy_minimal_registry(repo_root, tmp_path)
    raw_dir = tmp_path / "corpus" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    (raw_dir / "mau_01052026_test.pdf").write_bytes(b"%PDF-1.4 synthetic test pdf")

    result = sync_raw_corpus(tmp_path)
    assert len(result.added_docs) == 1
    assert result.catalog_path.is_file()
    catalog_text = result.catalog_path.read_text(encoding="utf-8")
    assert "| STT | Số/Ký hiệu | Ngày ban hành | Trích yếu |" in catalog_text
    assert "| 1 |" in catalog_text
    assert "01/05/2026" in catalog_text

    # Registry must still pass full schema + relation validation after auto-registration.
    errors = validate_repository(tmp_path, check_sha256=False, check_adapters=False)
    assert errors == [], f"Validation failed after sync_raw_corpus: {errors}"
