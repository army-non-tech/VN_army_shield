"""Tests for Level-2 scoring engine, N/A rebalancing, Red Flag cap, and schema validation."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator

from vnarmy_shield.models import Finding, LegalCitation, UnscannedFile
from vnarmy_shield.registry import load_rules
from vnarmy_shield.reporter import report_to_dict
from vnarmy_shield.scorer import score_audit


def _make_finding(
    rule_id: str,
    layer: str,
    severity: str,
    file_path: str = "sample.py",
    line: int = 1,
) -> Finding:
    return Finding(
        rule_id=rule_id,
        layer=layer,
        severity=severity,
        title=f"Synthetic {severity} finding",
        file_path=file_path,
        line=line,
        excerpt="[REDACTED]",
        legal_citations=(
            LegalCitation(
                doc_id="vn-luat-116-2025",
                article="Điều 1",
                clause=None,
                note="Synthetic citation",
            ),
        ),
        remediation="Synthetic remediation step.",
    )


def test_score_clean_project_is_10_pass(repo_root: Path) -> None:
    _, _, policy = load_rules(repo_root)
    report = score_audit(
        target_name="clean-sample",
        findings=[],
        scanned_files=5,
        unscanned_files=[],
        scoring_policy=policy,
    )
    assert report.total_score == 10.0
    assert report.verdict == "pass"
    assert report.red_flag_triggered is False
    assert report.red_flag_reasons == ()
    assert report.coverage_ratio == 1.0


def test_score_conditional_range(repo_root: Path) -> None:
    _, _, policy = load_rules(repo_root)
    # Two high findings in technical_infrastructure (-4.0 -> 6.0)
    # and one high finding in data_governance (-2.0 -> 8.0)
    # Total = 0.35*6.0 + 0.35*8.0 + 0.30*10.0 = 2.1 + 2.8 + 3.0 = 7.9 (conditional)
    findings = [
        _make_finding("R-1", "technical_infrastructure", "high"),
        _make_finding("R-2", "technical_infrastructure", "high"),
        _make_finding("R-3", "data_governance", "high"),
    ]
    report = score_audit("mid-sample", findings, 4, [], policy)
    assert 6.0 <= report.total_score <= 8.4
    assert report.total_score == 7.9
    assert report.verdict == "conditional"
    assert report.red_flag_triggered is False


def test_score_fail_without_red_flag(repo_root: Path) -> None:
    _, _, policy = load_rules(repo_root)
    # Drive all 3 layers well below 6.0 using high severity only (no red_flag)
    findings = [
        _make_finding(f"H-{i}", layer, "high")
        for layer in ("technical_infrastructure", "data_governance", "security_regulations")
        for i in range(3)
    ]
    report = score_audit("weak-sample", findings, 3, [], policy)
    assert report.red_flag_triggered is False
    assert report.total_score < 6.0
    assert report.verdict == "fail"


def test_score_red_flag_caps_at_3_and_fails(repo_root: Path) -> None:
    _, _, policy = load_rules(repo_root)
    # One red_flag in security_regulations -> raw weighted = 0.35*10 + 0.35*10 + 0.30*0 = 7.0
    # Must be capped at <= 3.0 and verdict=fail.
    findings = [_make_finding("MDS-L3-001", "security_regulations", "red_flag")]
    report = score_audit("redflag-sample", findings, 2, [], policy)
    assert report.red_flag_triggered is True
    assert report.total_score <= 3.0
    assert report.verdict == "fail"
    assert len(report.red_flag_reasons) == 1


def test_score_na_layer_rebalances_one_and_two_layers(repo_root: Path) -> None:
    _, _, policy = load_rules(repo_root)
    # Mark technical_infrastructure N/A -> data_governance (0.35/0.65) + security_regulations (0.30/0.65)
    report_one_na = score_audit(
        "one-na",
        [],
        2,
        [],
        policy,
        na_layers={"technical_infrastructure"},
    )
    assert report_one_na.layer_scores["technical_infrastructure"].applicable is False
    assert report_one_na.layer_scores["technical_infrastructure"].score is None
    assert report_one_na.layer_scores["technical_infrastructure"].weight == 0.0
    total_w1 = (
        report_one_na.layer_scores["data_governance"].weight
        + report_one_na.layer_scores["security_regulations"].weight
    )
    assert abs(total_w1 - 1.0) < 1e-3
    assert report_one_na.total_score == 10.0

    # Mark two layers N/A -> remaining layer gets weight 1.0
    report_two_na = score_audit(
        "two-na",
        [_make_finding("R-1", "security_regulations", "high")],
        2,
        [],
        policy,
        na_layers={"technical_infrastructure", "data_governance"},
    )
    sec = report_two_na.layer_scores["security_regulations"]
    assert sec.applicable is True
    assert sec.weight == 1.0
    assert sec.score == 8.0
    assert report_two_na.total_score == 8.0
    assert report_two_na.verdict == "conditional"


def test_score_all_layers_na_or_unknown_raises_value_error(repo_root: Path) -> None:
    _, _, policy = load_rules(repo_root)
    with pytest.raises(ValueError, match="Cannot mark all security layers as N/A"):
        score_audit(
            "all-na",
            [],
            1,
            [],
            policy,
            na_layers={
                "technical_infrastructure",
                "data_governance",
                "security_regulations",
            },
        )

    with pytest.raises(ValueError, match="Unknown N/A layer"):
        score_audit("bad-na", [], 1, [], policy, na_layers={"invalid_layer"})


def test_report_to_dict_matches_audit_report_schema(repo_root: Path) -> None:
    _, _, policy = load_rules(repo_root)
    schema_path = repo_root / "registry" / "schemas" / "audit-report.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    report = score_audit(
        target_name="schema-check",
        findings=[_make_finding("MDS-L3-001", "security_regulations", "red_flag")],
        scanned_files=3,
        unscanned_files=[UnscannedFile(path="blob.bin", reason="binary_file")],
        scoring_policy=policy,
    )
    payload = report_to_dict(report)
    validator = Draft202012Validator(schema)
    errors = list(validator.iter_errors(payload))
    assert errors == [], f"Schema validation errors: {[e.message for e in errors]}"
