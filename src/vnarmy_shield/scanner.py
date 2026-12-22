"""Read-only project scanner for VN_army_shield Level-2 audits."""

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

_TRUSTED_PUBLIC_LAW_DOMAINS: tuple[str, ...] = (
    "vbpl.vn",
    "thuvienphapluat.vn",
    "chinhphu.vn",
    "congbao.chinhphu.vn",
    "vanban.chinhphu.vn",
    "mod.gov.vn",
    "quochoi.vn",
    "bqp.vn",
)
_TRUSTED_URL_RE = re.compile(
    r"https://(?:[a-z0-9-]+\.)?(?:"
    + "|".join(re.escape(d) for d in _TRUSTED_PUBLIC_LAW_DOMAINS)
    + r")(?:/[^\s'\"#]*)?",
    re.IGNORECASE,
)
_PUBLIC_LAW_EXCEPTION_RE = re.compile(
    r"PUBLIC_LAW_EXCEPTION\s*:\s*[^\r\n]*?(?P<url>https://[^\s'\"#]+)",
    re.IGNORECASE,
)
_PUBLIC_SOURCE_RE = re.compile(
    r"(?im)^\s*public_source\s*:\s*(?P<val>[^\r\n#]+)"
)
DEFAULT_MAX_FILES = 10_000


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


def _is_trusted_public_source(value: str) -> bool:
    cleaned = value.strip().strip("\"'")
    return bool(_TRUSTED_URL_RE.search(cleaned))


def _has_public_law_exception(text: str) -> bool:
    for match in _PUBLIC_LAW_EXCEPTION_RE.finditer(text):
        if _is_trusted_public_source(match.group("url")):
            return True
    for match in _PUBLIC_SOURCE_RE.finditer(text):
        if _is_trusted_public_source(match.group("val")):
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
    max_files: int = DEFAULT_MAX_FILES,
) -> tuple[list[Finding], int, list[UnscannedFile]]:
    """Read-only scan of target_path against audit rules with symlink protection."""
    raw_target = Path(target_path)
    try:
        root = raw_target.resolve(strict=True)
    except (OSError, RuntimeError) as exc:
        raise FileNotFoundError(f"Target path does not exist or is unreadable: {target_path}") from exc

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

    processed_files = 0
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        current_dir = Path(dirpath)
        kept_dirs: list[str] = []
        for d in sorted(dirnames):
            if d in IGNORED_DIRS:
                continue
            subdir = current_dir / d
            if subdir.is_symlink() and not _is_within_root(subdir, root):
                unscanned.append(
                    UnscannedFile(
                        path=subdir.relative_to(root).as_posix(),
                        reason="symlink_escape",
                    )
                )
                continue
            kept_dirs.append(d)
        dirnames[:] = kept_dirs

        for name in sorted(filenames):
            candidate = current_dir / name
            rel_path = candidate.relative_to(root).as_posix()

            if processed_files >= max_files:
                unscanned.append(UnscannedFile(path=rel_path, reason="file_limit_exceeded"))
                continue
            processed_files += 1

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
