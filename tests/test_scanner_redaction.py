"""Tests for redaction utilities and read-only Level-2 scanner."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

from vnarmy_shield.redaction import MAX_EXCERPT_LENGTH, redact_text
from vnarmy_shield.registry import load_rules
from vnarmy_shield.scanner import scan_target


def _snapshot_dir(root: Path) -> dict[str, tuple[int, str]]:
    """Capture mtime_ns and sha256 for every file under root."""
    snap: dict[str, tuple[int, str]] = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            snap[path.relative_to(root).as_posix()] = (path.stat().st_mtime_ns, digest)
    return snap


def test_redact_text_masks_secrets_pii_and_internal_ip() -> None:
    fake_api_key = "sk-fake00000000000000000000"
    fake_bearer = "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.synthetic"
    fake_cccd = "012345678901"
    fake_ip = "10.20.30.40"

    raw = f"key={fake_api_key} auth={fake_bearer} cccd={fake_cccd} ip={fake_ip}"
    redacted = redact_text(raw)

    assert fake_api_key not in redacted
    assert "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9" not in redacted
    assert fake_cccd not in redacted
    assert fake_ip not in redacted
    assert "[REDACTED]" in redacted


def test_redact_text_truncates_to_max_excerpt_length() -> None:
    long_text = "a" * (MAX_EXCERPT_LENGTH + 80)
    redacted = redact_text(long_text)
    assert len(redacted) == MAX_EXCERPT_LENGTH
    assert redacted.endswith("...")


def test_scan_clean_project_has_zero_findings(
    repo_root: Path, fixtures_dir: Path
) -> None:
    _, rules, _ = load_rules(repo_root)
    clean_dir = fixtures_dir / "sample_clean_project"
    findings, scanned_count, unscanned = scan_target(clean_dir, rules)

    assert findings == []
    assert unscanned == []
    assert scanned_count == 3


def test_scan_redflag_project_read_only_redacted_and_exception(
    repo_root: Path, fixtures_dir: Path
) -> None:
    _, rules, _ = load_rules(repo_root)
    target_dir = fixtures_dir / "sample_redflag_project"
    before = _snapshot_dir(target_dir)

    findings, scanned_count, unscanned = scan_target(target_dir, rules)
    after = _snapshot_dir(target_dir)

    assert before == after, "scan_target must not modify mtime or content of scanned files"
    assert scanned_count == 3  # leak.py, secret_doc.md, public_law_sample.md

    unscanned_map = {item.path: item.reason for item in unscanned}
    assert unscanned_map.get("blob.bin") == "binary_file"

    rule_files = {(f.rule_id, f.file_path) for f in findings}
    assert ("MDS-L1-002", "leak.py") in rule_files
    assert ("MDS-L1-001", "leak.py") in rule_files
    assert ("MDS-L3-001", "secret_doc.md") in rule_files
    assert ("MDS-L3-002", "secret_doc.md") in rule_files

    # PUBLIC_LAW_EXCEPTION exempts public_law_sample.md from MDS-L3-001 & MDS-L3-002
    assert not any(
        f.file_path == "public_law_sample.md" and f.rule_id in {"MDS-L3-001", "MDS-L3-002"}
        for f in findings
    )

    # Secondary leakage prevention: raw synthetic secret must not appear in excerpts
    for finding in findings:
        assert "sk-fake00000000000000000000" not in finding.excerpt
        assert "012345678901" not in finding.excerpt


def test_scan_classifies_unscanned_binary_large_and_pdf(
    repo_root: Path, tmp_path: Path
) -> None:
    _, rules, _ = load_rules(repo_root)
    (tmp_path / "ok.txt").write_text("clean synthetic text\n", encoding="utf-8")
    (tmp_path / "data.bin").write_bytes(b"\x00\x01binary")
    (tmp_path / "big.txt").write_text("x" * 200, encoding="utf-8")
    (tmp_path / "scan.pdf").write_bytes(b"%PDF-1.4 synthetic")

    findings, scanned_count, unscanned = scan_target(tmp_path, rules, max_file_bytes=100)
    assert findings == []
    assert scanned_count == 1

    reasons = {item.path: item.reason for item in unscanned}
    assert reasons == {
        "data.bin": "binary_file",
        "big.txt": "file_too_large",
        "scan.pdf": "pdf_unextractable",
    }


def test_scan_blocks_symlink_escape(
    repo_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _, rules, _ = load_rules(repo_root)
    target_dir = tmp_path / "target"
    target_dir.mkdir()
    escape_file = target_dir / "escape_link.txt"
    escape_file.write_text("synthetic content", encoding="utf-8")

    # Simulate symlink pointing outside target_dir without requiring OS symlink privileges.
    monkeypatch.setattr(Path, "is_symlink", lambda self: self.name == "escape_link.txt")
    monkeypatch.setattr("vnarmy_shield.scanner._is_within_root", lambda path, root: False)

    findings, scanned_count, unscanned = scan_target(target_dir, rules)
    assert findings == []
    assert scanned_count == 0
    assert [(u.path, u.reason) for u in unscanned] == [("escape_link.txt", "symlink_escape")]


def test_scan_missing_target_raises_file_not_found(repo_root: Path, tmp_path: Path) -> None:
    _, rules, _ = load_rules(repo_root)
    with pytest.raises(FileNotFoundError):
        scan_target(tmp_path / "does_not_exist", rules)
