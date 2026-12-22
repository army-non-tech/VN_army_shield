"""Offline-first registry loader, validator, lookup, and coverage matrix renderer."""

from __future__ import annotations

import hashlib
import json
import math
import re
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

from .compiler import ADAPTER_TARGETS, count_words
from .models import (
    AuditRule,
    CurationDecision,
    DocStatus,
    DocumentRecord,
    DocumentRelation,
    LAYERS,
    LayerDef,
    LegalCitation,
    PublicKeywordException,
    RelationType,
)

DOC_ID_RE = re.compile(r"\bvn-[a-z0-9]+(?:-[a-z0-9]+)*\b")

_SCHEMA_TARGETS: tuple[tuple[str, str], ...] = (
    ("registry/documents.yaml", "registry/schemas/documents.schema.json"),
    ("registry/curation-decisions.yaml", "registry/schemas/curation-decisions.schema.json"),
    ("rules/core-shield.yaml", "registry/schemas/rules.schema.json"),
    ("rules/audit-checks.yaml", "registry/schemas/rules.schema.json"),
    ("rules/scoring-policy.yaml", "registry/schemas/scoring-policy.schema.json"),
)


def _safe_resolve(repo_root: Path, rel_path: str) -> Path | None:
    """Resolve rel_path strictly inside repo_root to prevent path traversal."""
    root = repo_root.resolve()
    candidate = Path(rel_path)
    if candidate.is_absolute():
        return None
    resolved = (root / candidate).resolve()
    if not resolved.is_relative_to(root):
        return None
    return resolved


def _read_yaml(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def _read_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _parse_document(raw: dict[str, Any]) -> DocumentRecord:
    relations = tuple(
        DocumentRelation(
            type=str(rel["type"]),
            target_id=str(rel["target_id"]),
            note=str(rel.get("note", "")),
        )
        for rel in raw.get("relations", [])
    )
    exc_raw = raw.get("public_keyword_exception")
    exc = (
        PublicKeywordException(
            approved=bool(exc_raw["approved"]),
            reason=str(exc_raw["reason"]),
            keywords=tuple(str(k) for k in exc_raw.get("keywords", [])),
        )
        if exc_raw is not None
        else None
    )
    return DocumentRecord(
        id=str(raw["id"]),
        number=str(raw["number"]),
        title=str(raw["title"]),
        doc_type=str(raw["doc_type"]),
        issuer=str(raw["issuer"]),
        issued_date=str(raw["issued_date"]),
        public_source=str(raw["public_source"]),
        primary_layer=str(raw["primary_layer"]),
        cross_cutting_layers=tuple(str(x) for x in raw.get("cross_cutting_layers", [])),
        status=str(raw["status"]),
        canonical=bool(raw["canonical"]),
        file_path=str(raw["file_path"]),
        sha256=str(raw["sha256"]),
        page_count=int(raw["page_count"]),
        text_extractable=bool(raw["text_extractable"]),
        relations=relations,
        public_keyword_exception=exc,
        summary=str(raw.get("summary", "")),
    )


def load_documents(repo_root: Path) -> tuple[list[LayerDef], list[DocumentRecord]]:
    """Load layer definitions and document records from registry/documents.yaml."""
    data = _read_yaml(repo_root / "registry" / "documents.yaml") or {}
    layers = [
        LayerDef(
            id=str(item["id"]),
            name_vi=str(item["name_vi"]),
            name_en=str(item["name_en"]),
            scope=str(item["scope"]),
        )
        for item in data.get("layers", [])
    ]
    documents = [_parse_document(item) for item in data.get("documents", [])]
    return layers, documents


def load_curation_decisions(repo_root: Path) -> list[CurationDecision]:
    """Load curation decisions from registry/curation-decisions.yaml."""
    data = _read_yaml(repo_root / "registry" / "curation-decisions.yaml") or {}
    decisions: list[CurationDecision] = []
    for item in data.get("decisions", []):
        gates = {str(k): bool(v) for k, v in (item.get("gates") or {}).items()}
        decisions.append(
            CurationDecision(
                source_filename=str(item["source_filename"]),
                stored_path=str(item["stored_path"]) if item.get("stored_path") is not None else None,
                doc_id=str(item["doc_id"]) if item.get("doc_id") is not None else None,
                sha256=str(item["sha256"]),
                decision=str(item["decision"]),
                primary_layer=str(item["primary_layer"]),
                gates=gates,
                rationale=str(item["rationale"]),
                security_exception_note=(
                    str(item["security_exception_note"])
                    if item.get("security_exception_note") is not None
                    else None
                ),
            )
        )
    return decisions


def load_rules(repo_root: Path) -> tuple[dict[str, Any], list[AuditRule], dict[str, Any]]:
    """Load Level 1 core shield, Level 2 audit checks, and scoring policy."""
    core_shield_data = _read_yaml(repo_root / "rules" / "core-shield.yaml") or {}
    audit_checks_data = _read_yaml(repo_root / "rules" / "audit-checks.yaml") or {}
    scoring_policy_data = _read_yaml(repo_root / "rules" / "scoring-policy.yaml") or {}

    audit_rules: list[AuditRule] = []
    for item in audit_checks_data.get("checks", []):
        citations = tuple(
            LegalCitation(
                doc_id=str(c["doc_id"]),
                article=str(c["article"]),
                clause=str(c["clause"]) if c.get("clause") is not None else None,
                note=str(c["note"]) if c.get("note") is not None else None,
            )
            for c in item.get("legal_citations", [])
        )
        audit_rules.append(
            AuditRule(
                id=str(item["id"]),
                layer=str(item["layer"]),
                severity=str(item["severity"]),
                title=str(item["title"]),
                description=str(item["description"]),
                patterns=tuple(str(p) for p in item.get("patterns", [])),
                file_globs=tuple(str(g) for g in item.get("file_globs", [])),
                legal_citations=citations,
                remediation=str(item["remediation"]),
                allow_public_law_exception=bool(item.get("allow_public_law_exception", False)),
            )
        )
    return core_shield_data, audit_rules, scoring_policy_data


def _validate_schemas(repo_root: Path, errors: list[str]) -> None:
    for data_rel, schema_rel in _SCHEMA_TARGETS:
        data_path = repo_root / data_rel
        schema_path = repo_root / schema_rel
        if not data_path.is_file():
            errors.append(f"[schema] Thiếu tệp dữ liệu: {data_rel}")
            continue
        if not schema_path.is_file():
            errors.append(f"[schema] Thiếu tệp schema: {schema_rel}")
            continue
        try:
            data = _read_yaml(data_path)
            schema = _read_json(schema_path)
        except Exception as exc:
            errors.append(f"[schema] Không thể đọc {data_rel} / {schema_rel}: {exc}")
            continue
        validator = Draft202012Validator(schema)
        for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
            loc = ".".join(str(p) for p in err.path) or "<root>"
            errors.append(f"[schema] {data_rel} tại {loc}: {err.message}")


def _validate_relations_and_sync(
    repo_root: Path,
    documents: list[DocumentRecord],
    decisions: list[CurationDecision],
    audit_rules: list[AuditRule],
    errors: list[str],
) -> None:
    docs_by_id = {doc.id: doc for doc in documents}
    if len(docs_by_id) != len(documents):
        seen: set[str] = set()
        for doc in documents:
            if doc.id in seen:
                errors.append(f"[registry] Trùng lặp doc_id: {doc.id}")
            seen.add(doc.id)

    decision_by_doc_id = {d.doc_id: d.decision for d in decisions if d.doc_id}

    for doc in documents:
        if doc.status == DocStatus.SUPERSEDED.value and doc.canonical:
            errors.append(
                f"[sync] Văn bản {doc.id} có trạng thái superseded nhưng canonical=true."
            )
        for rel in doc.relations:
            target = docs_by_id.get(rel.target_id)
            if target is None:
                errors.append(
                    f"[relation] {doc.id} dẫn chiếu target_id không tồn tại: {rel.target_id}"
                )
            elif (
                rel.type == RelationType.OVERLAPS.value
                and target.primary_layer == doc.primary_layer
                and doc.canonical
                and target.canonical
            ):
                errors.append(
                    f"[relation] Quan hệ overlaps cùng cấp chưa xử lý giữa {doc.id} và {target.id} ({doc.primary_layer})."
                )

    def _is_inactive(doc_id: str) -> str | None:
        if doc_id not in docs_by_id:
            return "không tồn tại trong documents.yaml"
        doc = docs_by_id[doc_id]
        if doc.status == DocStatus.DEFERRED.value:
            return "đang ở trạng thái deferred"
        dec = decision_by_doc_id.get(doc_id)
        if dec in ("deferred", "rejected"):
            return f"có quyết định sàng lọc '{dec}'"
        return None

    for rule in audit_rules:
        for cite in rule.legal_citations:
            reason = _is_inactive(cite.doc_id)
            if reason is not None:
                errors.append(
                    f"[sync] Quy tắc {rule.id} (audit-checks.yaml) dẫn chiếu {cite.doc_id} ({reason})."
                )

    layers_dir = repo_root / "knowledge" / "layers"
    if layers_dir.is_dir():
        for md_path in sorted(layers_dir.glob("*.md")):
            text = md_path.read_text(encoding="utf-8")
            rel_name = md_path.relative_to(repo_root).as_posix()
            for doc_id in sorted(set(DOC_ID_RE.findall(text))):
                reason = _is_inactive(doc_id)
                if reason is not None:
                    errors.append(
                        f"[sync] Tài liệu {rel_name} dẫn chiếu {doc_id} ({reason})."
                    )


def _validate_coverage(documents: list[DocumentRecord], errors: list[str]) -> None:
    for layer_id in LAYERS:
        has_effective_canonical = any(
            doc.primary_layer == layer_id
            and doc.status == DocStatus.EFFECTIVE.value
            and doc.canonical
            for doc in documents
        )
        if not has_effective_canonical:
            errors.append(
                f"[coverage] Tầng {layer_id} chưa có văn bản nào vừa effective vừa canonical=true."
            )


def _validate_files_and_sha256(
    repo_root: Path,
    documents: list[DocumentRecord],
    errors: list[str],
) -> None:
    for doc in documents:
        resolved = _safe_resolve(repo_root, doc.file_path)
        if resolved is None:
            errors.append(
                f"[security] Đường dẫn file_path của {doc.id} vượt ngoài repo_root: {doc.file_path}"
            )
            continue
        if not resolved.is_file():
            errors.append(
                f"[sha256] Thiếu tệp PDF cho {doc.id}: {doc.file_path}"
            )
            continue
        actual_hash = _sha256_file(resolved)
        if actual_hash != doc.sha256:
            errors.append(
                f"[sha256] Sai lệch SHA-256 cho {doc.id} ({doc.file_path}): "
                f"kỳ vọng {doc.sha256}, thực tế {actual_hash}"
            )


def _validate_regex_and_weights(
    audit_rules: list[AuditRule],
    scoring_policy: dict[str, Any],
    errors: list[str],
) -> None:
    for rule in audit_rules:
        for idx, pattern in enumerate(rule.patterns):
            try:
                re.compile(pattern)
            except re.error as exc:
                errors.append(
                    f"[regex] Quy tắc {rule.id} pattern[{idx}] không hợp lệ: {exc}"
                )

    for idx, entry in enumerate(scoring_policy.get("redaction_patterns", [])):
        pattern = entry if isinstance(entry, str) else str(entry.get("pattern", ""))
        label = entry.get("name", f"#{idx}") if isinstance(entry, dict) else f"#{idx}"
        try:
            re.compile(pattern)
        except re.error as exc:
            errors.append(
                f"[regex] scoring-policy redaction_patterns[{label}] không hợp lệ: {exc}"
            )

    weights = scoring_policy.get("layer_weights") or {}
    total = sum(float(v) for v in weights.values())
    if not math.isclose(total, 1.0, rel_tol=1e-6, abs_tol=1e-6):
        errors.append(
            f"[scoring] Tổng layer_weights phải xấp xỉ 1.0, hiện tại là {total:.6f}."
        )


def _validate_adapters(
    repo_root: Path,
    core_shield: dict[str, Any],
    errors: list[str],
) -> None:
    word_limits = core_shield.get("word_limits") or {}
    limits = {
        "compact": int(word_limits.get("compact_max", 1000)),
        "standard": int(word_limits.get("standard_max", 2500)),
    }
    for spec in ADAPTER_TARGETS:
        rel_output = spec["output"]
        variant = spec["variant"]
        max_words = limits.get(variant, 2500)
        target = _safe_resolve(repo_root, rel_output)
        if target is None:
            errors.append(
                f"[security] Đường dẫn adapter vượt ngoài repo_root: {rel_output}"
            )
            continue
        if not target.is_file():
            errors.append(f"[adapters] Thiếu tệp adapter: {rel_output}")
            continue
        word_count = count_words(target.read_text(encoding="utf-8"))
        if word_count > max_words:
            errors.append(
                f"[adapters] {rel_output} vượt ngưỡng từ ({variant}): {word_count} > {max_words}"
            )


def validate_repository(
    repo_root: Path,
    check_sha256: bool = True,
    check_adapters: bool = False,
) -> list[str]:
    """Validate schemas, relations, coverage, regexes, weights, SHA-256, and optional adapters."""
    errors: list[str] = []
    _validate_schemas(repo_root, errors)

    try:
        _, documents = load_documents(repo_root)
        decisions = load_curation_decisions(repo_root)
        core_shield, audit_rules, scoring_policy = load_rules(repo_root)
    except Exception as exc:
        errors.append(f"[load] Không thể nạp dữ liệu registry/rules: {exc}")
        return errors

    _validate_relations_and_sync(repo_root, documents, decisions, audit_rules, errors)
    _validate_coverage(documents, errors)
    _validate_regex_and_weights(audit_rules, scoring_policy, errors)

    if check_sha256:
        _validate_files_and_sha256(repo_root, documents, errors)

    if check_adapters:
        _validate_adapters(repo_root, core_shield, errors)

    return errors


def render_coverage_matrix(repo_root: Path) -> str:
    """Render Markdown coverage matrix for knowledge/coverage-matrix.md."""
    layers, documents = load_documents(repo_root)
    docs_by_id = {doc.id: doc for doc in documents}

    lines: list[str] = [
        "# Ma trận độ phủ văn bản pháp luật (3 tầng bảo mật)",
        "",
        "> Tài liệu được sinh tự động từ `registry/documents.yaml` phục vụ tra cứu ngoại tuyến (Offline-First).",
        "",
        "## 1. Thống kê độ phủ theo 3 tầng",
        "",
        "| Tầng | Mã tầng | Tổng (primary) | Hiệu lực (`effective`) | Chính (`canonical`) | Liên tầng (`cross_cutting`) | Đánh giá |",
        "| --- | --- | ---: | ---: | ---: | ---: | --- |",
    ]

    gaps: list[str] = []
    for layer in layers:
        primary_docs = [d for d in documents if d.primary_layer == layer.id]
        eff_count = sum(1 for d in primary_docs if d.status == DocStatus.EFFECTIVE.value)
        can_count = sum(1 for d in primary_docs if d.canonical)
        cross_count = sum(1 for d in documents if layer.id in d.cross_cutting_layers)
        ok = any(
            d.status == DocStatus.EFFECTIVE.value and d.canonical for d in primary_docs
        )
        status_label = "Đạt chuẩn" if ok else "Thiếu văn bản chuẩn"
        if not ok:
            gaps.append(
                f"Tầng `{layer.id}` ({layer.name_vi}) chưa có văn bản vừa `effective` vừa `canonical: true`."
            )
        lines.append(
            f"| {layer.name_vi} | `{layer.id}` | {len(primary_docs)} | {eff_count} | {can_count} | {cross_count} | {status_label} |"
        )

    lines.extend(
        [
            "",
            "## 2. Danh mục văn bản chuẩn (`canonical: true`)",
            "",
            "| `doc_id` | Số hiệu | Tên văn bản | Tầng chính | Liên tầng | Trạng thái | Trích xuất text |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    for doc in documents:
        if not doc.canonical:
            continue
        cross = ", ".join(f"`{c}`" for c in doc.cross_cutting_layers) if doc.cross_cutting_layers else "—"
        extractable = "Có" if doc.text_extractable else "Scan"
        lines.append(
            f"| `{doc.id}` | `{doc.number}` | {doc.title} | `{doc.primary_layer}` | {cross} | `{doc.status}` | {extractable} |"
        )

    deferred_docs = [d for d in documents if not d.canonical or d.status == DocStatus.DEFERRED.value]
    if deferred_docs:
        lines.extend(
            [
                "",
                "## 3. Văn bản tạm hoãn / ngoài bộ chuẩn (`canonical: false`)",
                "",
                "| `doc_id` | Số hiệu | Tên văn bản | Tầng chính | Trạng thái |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for doc in deferred_docs:
            lines.append(
                f"| `{doc.id}` | `{doc.number}` | {doc.title} | `{doc.primary_layer}` | `{doc.status}` |"
            )

    lines.extend(
        [
            "",
            "## 4. Quan hệ thứ bậc giữa các văn bản",
            "",
            "| Văn bản nguồn | Quan hệ | Văn bản đích | Ghi chú |",
            "| --- | --- | --- | --- |",
        ]
    )
    has_rel = False
    for doc in documents:
        for rel in doc.relations:
            has_rel = True
            target = docs_by_id.get(rel.target_id)
            target_label = f"`{rel.target_id}` ({target.number})" if target else f"`{rel.target_id}`"
            lines.append(
                f"| `{doc.id}` ({doc.number}) | `{rel.type}` | {target_label} | {rel.note} |"
            )
    if not has_rel:
        lines.append("| — | — | — | Chưa có quan hệ nào được khai báo. |")

    scan_docs = [d for d in documents if d.canonical and not d.text_extractable]
    if scan_docs:
        gaps.append(
            f"Có {len(scan_docs)} văn bản chuẩn là bản PDF scan (`text_extractable: false`) cần OCR khi trích dẫn nguyên văn chi tiết."
        )

    lines.extend(["", "## 5. Cảnh báo và khoảng trống", ""])
    if gaps:
        for gap in gaps:
            lines.append(f"- {gap}")
    else:
        lines.append("- Không phát hiện khoảng trống độ phủ nào ở cả 3 tầng.")

    lines.append("")
    return "\n".join(lines)


def lookup_documents(
    repo_root: Path,
    layer: str | None = None,
    status: str | None = None,
    query: str | None = None,
) -> list[DocumentRecord]:
    """Offline lookup by layer (primary or cross-cutting), status, and case-insensitive keyword."""
    _, documents = load_documents(repo_root)
    q = query.strip().casefold() if query else None
    results: list[DocumentRecord] = []
    for doc in documents:
        if layer and doc.primary_layer != layer and layer not in doc.cross_cutting_layers:
            continue
        if status and doc.status != status:
            continue
        if q:
            haystack = " ".join((doc.id, doc.number, doc.title, doc.summary)).casefold()
            if q not in haystack:
                continue
        results.append(doc)
    return results
