"""Redaction utilities to prevent secondary secret/PII leakage in audit outputs."""

from __future__ import annotations

import re

MAX_EXCERPT_LENGTH = 160

DEFAULT_REDACTION_PATTERNS: tuple[str, ...] = (
    r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----[\s\S]{0,4096}-----END (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
    r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
    r"\bsk-[A-Za-z0-9_-]{16,}\b",
    r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b",
    r"\bgithub_pat_[A-Za-z0-9_]{22,}\b",
    r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b",
    r"\bAKIA[0-9A-Z]{16}\b",
    r"\bAIza[0-9A-Za-z_-]{35}\b",
    r"(?i)\bBearer\s+[A-Za-z0-9._-]{16,}",
    r"(?i)(?:api_key|secret_key|access_token|auth_token|password|passwd|mat_khau)\s*[:=]\s*['\"]?[^\s'\"]{6,}['\"]?",
    r"(?<!\d)0\d{11}(?!\d)",
    r"(?i)(?:cccd|cmnd|căn\s*cước)\s*[:=#-]?\s*\d{9,12}\b",
    r"(?<!\d)(?:\+84|0)(?:3|5|7|8|9)\d{8}(?!\d)",
    r"(?<!\d)(?:10\.(?:\d{1,3}\.){2}\d{1,3}|172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3})(?!\d)",
)


def redact_text(text: str, patterns: list[str] | None = None) -> str:
    """Redact sensitive matches with [REDACTED] and truncate snippet to 160 chars."""
    if not text:
        return ""

    active_patterns = list(DEFAULT_REDACTION_PATTERNS)
    if patterns:
        seen = set(active_patterns)
        for p in patterns:
            if p and p not in seen:
                active_patterns.append(p)
                seen.add(p)
    redacted = text
    for raw_pattern in active_patterns:
        if not raw_pattern:
            continue
        redacted = re.sub(raw_pattern, "[REDACTED]", redacted)

    collapsed = re.sub(r"\s+", " ", redacted).strip()
    if len(collapsed) > MAX_EXCERPT_LENGTH:
        return collapsed[: MAX_EXCERPT_LENGTH - 3] + "..."
    return collapsed
