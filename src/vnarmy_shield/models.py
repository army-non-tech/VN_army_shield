"""Immutable data models and constants for VN_army_shield."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class SecurityLayer(StrEnum):
    TECHNICAL_INFRASTRUCTURE = "technical_infrastructure"
    DATA_GOVERNANCE = "data_governance"
    SECURITY_REGULATIONS = "security_regulations"


LAYERS: tuple[str, ...] = (
    SecurityLayer.TECHNICAL_INFRASTRUCTURE.value,
    SecurityLayer.DATA_GOVERNANCE.value,
    SecurityLayer.SECURITY_REGULATIONS.value,
)


class DocType(StrEnum):
    LAW = "law"
    DECREE = "decree"
    DECISION = "decision"
    CIRCULAR = "circular"
    STANDARD = "standard"


class DocStatus(StrEnum):
    EFFECTIVE = "effective"
    AMENDED = "amended"
    SUPERSEDED = "superseded"
    DEFERRED = "deferred"


class RelationType(StrEnum):
    GUIDES = "guides"
    DETAILS = "details"
    AMENDS = "amends"
    SUPERSEDES = "supersedes"
    OVERLAPS = "overlaps"


class DecisionStatus(StrEnum):
    ACCEPTED = "accepted"
    DEFERRED = "deferred"
    REJECTED = "rejected"


class Severity(StrEnum):
    RED_FLAG = "red_flag"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Verdict(StrEnum):
    PASS = "pass"
    CONDITIONAL = "conditional"
    FAIL = "fail"


@dataclass(frozen=True)
class LayerDef:
    id: str
    name_vi: str
    name_en: str
    scope: str


@dataclass(frozen=True)
class DocumentRelation:
    type: str
    target_id: str
    note: str = ""


@dataclass(frozen=True)
class PublicKeywordException:
    approved: bool
    reason: str
    keywords: tuple[str, ...] = ()


@dataclass(frozen=True)
class DocumentRecord:
    id: str
    number: str
    title: str
    doc_type: str
    issuer: str
    issued_date: str
    public_source: str
    primary_layer: str
    cross_cutting_layers: tuple[str, ...]
    status: str
    canonical: bool
    file_path: str
    sha256: str
    page_count: int
    text_extractable: bool
    relations: tuple[DocumentRelation, ...] = ()
    public_keyword_exception: PublicKeywordException | None = None
    summary: str = ""


@dataclass(frozen=True)
class CurationDecision:
    source_filename: str
    stored_path: str | None
    doc_id: str | None
    sha256: str
    decision: str
    primary_layer: str
    gates: dict[str, bool]
    rationale: str
    security_exception_note: str | None = None


@dataclass(frozen=True)
class LegalCitation:
    doc_id: str
    article: str
    clause: str | None = None
    note: str | None = None


@dataclass(frozen=True)
class AuditRule:
    id: str
    layer: str
    severity: str
    title: str
    description: str
    patterns: tuple[str, ...]
    file_globs: tuple[str, ...]
    legal_citations: tuple[LegalCitation, ...]
    remediation: str
    allow_public_law_exception: bool = False


@dataclass(frozen=True)
class Finding:
    rule_id: str
    layer: str
    severity: str
    title: str
    file_path: str
    line: int | None
    excerpt: str
    legal_citations: tuple[LegalCitation, ...]
    remediation: str


@dataclass(frozen=True)
class LayerScore:
    layer: str
    applicable: bool
    weight: float
    score: float | None
    findings_count: int = 0


@dataclass(frozen=True)
class UnscannedFile:
    path: str
    reason: str


@dataclass(frozen=True)
class AuditReport:
    schema_version: str
    generated_at: str
    target_name: str
    mode: str
    scanned_files: int
    unscanned_files: int
    coverage_ratio: float
    unscanned_list: tuple[UnscannedFile, ...]
    layer_scores: dict[str, LayerScore]
    red_flag_triggered: bool
    red_flag_reasons: tuple[str, ...]
    total_score: float
    verdict: str
    findings: tuple[Finding, ...] = field(default_factory=tuple)
    remediations: tuple[str, ...] = field(default_factory=tuple)
