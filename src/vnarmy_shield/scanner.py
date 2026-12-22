"""Read-only project scanner for VNArmy Shield Level-2 audits."""

from __future__ import annotations

import os
import re
from pathlib import Path, PurePosixPath

from vnarmy_shield.models import AuditRule, Finding, UnscannedFile
from vnarmy_shield.redaction import redact_text

IGNORED_DIRS: frozenset[str] = frozenset(
    {
        ".git",
        "node_modules",
        "__pycache__",
        ".venv",
        "venv",
        ".pytest_cache",
        ".mypy_cache",
    }
)

_PUBLIC_LAW_EXCEPTION_RE = re.compile(r"PUBLIC_LAW_EXCEPTION\s*:")
_PUBLIC_SOURCE_RE = re.compile(
    r"(?im)^\s*public_source\s*:\s*(?P<val>[^\r\n#]+)"
)
_INVALID_PUBLIC_SOURCE_VALUES = frozenset(
    {"", "null", "none", '""', "''", "unknown", "unverified", "chưa xác minh"}
)


def _matches_any_glob(rel_path: str, globs: tuple[str, ...]) -> bool:
    if not globs:
        return True
    posix_path = PurePosixPath(rel_path)
    for pattern in globs:
        if posix_path.match(pattern):
            return True
        if pattern.startswith("**/") and posix_path.match(pattern[3:]):
            return True
    return False


def _has_public_law_exception(text: str) -> bool:
    if _PUBLIC_LAW_EXCEPTION_RE.search(text):
        return True
    for match in _PUBLIC_SOURCE_RE.finditer(text):
        val = match.group("val").strip().strip("\"'").lower()
        if val and val not in _INVALID_PUBLIC_SOURCE_VALUES:
            return True
    return False


def _is_within_root(path: Path, root: Path) -> bool:
    try:
        resolved = path.resolve(strict=True)
    except (OSError, RuntimeError):
        return False
    return resolved.is_relative_to(root)


def _scan_single_file(
    file_path: Path,
    rel_path: str,
    compiled_rules: list[tuple[AuditRule, list[re.Pattern[str]]]],
    redaction_patterns: list[str] | None,
    max_file_bytes: int,
    findings: list[Finding],
    unscanned: list[UnscannedFile],
) -> bool:
    """Scan one file in read-only mode. Returns True if scanned, False if unscanned."""
    if file_path.suffix.lower() == ".pdf":
        unscanned.append(UnscannedFile(path=rel_path, reason="pdf_unextractable"))
        return False

    try:
        size = file_path.stat().st_size
    except OSError:
        unscanned.append(UnscannedFile(path=rel_path, reason="read_error"))
        return False

    if size > max_file_bytes:
        unscanned.append(UnscannedFile(path=rel_path, reason="file_too_large"))
        return False

    try:
        raw = file_path.read_bytes()
    except OSError:
        unscanned.append(UnscannedFile(path=rel_path, reason="read_error"))
        return False

    if b"\x00" in raw:
        unscanned.append(UnscannedFile(path=rel_path, reason="binary_file"))
        return False

    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        unscanned.append(UnscannedFile(path=rel_path, reason="decode_error"))
        return False

    has_exception = _has_public_law_exception(text)
    lines = text.splitlines()

    for rule, patterns in compiled_rules:
        if rule.allow_public_law_exception and has_exception:
            continue
        if not _matches_any_glob(rel_path, rule.file_globs):
            continue
        for line_no, line in enumerate(lines, start=1):
            if any(pat.search(line) for pat in patterns):
                findings.append(
                    Finding(
                        rule_id=rule.id,
                        layer=rule.layer,
                        severity=rule.severity,
                        title=rule.title,
                        file_path=rel_path,
                        line=line_no,
                        excerpt=redact_text(line, redaction_patterns),
                        legal_citations=rule.legal_citations,
                        remediation=rule.remediation,
                    )
                )

    return True


def scan_target(
    target_path: Path,
    rules: list[AuditRule],
    redaction_patterns: list[str] | None = None,
    max_file_bytes: int = 2_000_000,
) -> tuple[list[Finding], int, list[UnscannedFile]]:
    """Read-only scan of target_path against audit rules with symlink protection."""
    root = Path(target_path).resolve()
    if not root.exists():
        raise FileNotFoundError(f"Target path does not exist: {target_path}")

    compiled_rules: list[tuple[AuditRule, list[re.Pattern[str]]]] = [
        (rule, [re.compile(p) for p in rule.patterns]) for rule in rules
    ]

    findings: list[Finding] = []
    unscanned: list[UnscannedFile] = []
    scanned_count = 0

    if root.is_file():
        if _scan_single_file(
            root,
            root.name,
            compiled_rules,
            redaction_patterns,
            max_file_bytes,
            findings,
            unscanned,
        ):
            scanned_count += 1
        return findings, scanned_count, unscanned

    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = [d for d in sorted(dirnames) if d not in IGNORED_DIRS]
        current_dir = Path(dirpath)

        for name in sorted(filenames):
            candidate = current_dir / name
            rel_path = candidate.relative_to(root).as_posix()

            if candidate.is_symlink():
                if not _is_within_root(candidate, root):
                    unscanned.append(UnscannedFile(path=rel_path, reason="symlink_escape"))
                    continue
                resolved = candidate.resolve()
                if not resolved.is_file():
                    continue
                target_file = resolved
            else:
                if not _is_within_root(candidate, root):
                    unscanned.append(UnscannedFile(path=rel_path, reason="symlink_escape"))
                    continue
                target_file = candidate

            if _scan_single_file(
                target_file,
                rel_path,
                compiled_rules,
                redaction_patterns,
                max_file_bytes,
                findings,
                unscanned,
            ):
                scanned_count += 1

    return findings, scanned_count, unscanned
