"""Scoring engine for VN_army_shield Level-2 audits."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from vnarmy_shield.models import (
    LAYERS,
    AuditReport,
    Finding,
    LayerScore,
    Severity,
    UnscannedFile,
    Verdict,
)


def score_audit(
    target_name: str,
    findings: list[Finding],
    scanned_files: int,
    unscanned_files: list[UnscannedFile],
    scoring_policy: dict[str, Any],
    na_layers: set[str] | None = None,
    mode: str = "offline_local",
) -> AuditReport:
    """Compute per-layer and total scores on a 0-10 scale with Red Flag capping."""
    na_set = set(na_layers or ())
    unknown_layers = na_set - set(LAYERS)
    if unknown_layers:
        raise ValueError(f"Unknown N/A layer(s): {sorted(unknown_layers)}")

    applicable_layers = [layer for layer in LAYERS if layer not in na_set]
    if not applicable_layers:
        raise ValueError("Cannot mark all security layers as N/A.")

    schema_version = str(scoring_policy.get("schema_version", "1.0"))
    layer_weights = scoring_policy["layer_weights"]
    severity_penalties = scoring_policy["severity_penalties"]
    thresholds = scoring_policy["thresholds"]
    pass_min = float(thresholds["pass_min"])
    conditional_min = float(thresholds["conditional_min"])
    red_flag_cap = float(scoring_policy["red_flag_score_cap"])
    na_rebalance = bool(scoring_policy.get("na_layer_rebalance", True))

    raw_weight_sum = sum(float(layer_weights[layer]) for layer in applicable_layers)
    if raw_weight_sum <= 0:
        raise ValueError("Sum of applicable layer weights must be positive.")

    layer_scores: dict[str, LayerScore] = {}
    weighted_total = 0.0

    for layer in LAYERS:
        layer_findings = [f for f in findings if f.layer == layer]
        if layer in na_set:
            layer_scores[layer] = LayerScore(
                layer=layer,
                applicable=False,
                weight=0.0,
                score=None,
                findings_count=len(layer_findings),
            )
            continue

        raw_weight = float(layer_weights[layer])
        effective_weight = raw_weight / raw_weight_sum if na_rebalance else raw_weight

        raw_score = 10.0
        for finding in layer_findings:
            penalty = float(severity_penalties[finding.severity])
            raw_score -= penalty
        clamped_score = max(0.0, min(10.0, raw_score))
        rounded_score = round(clamped_score, 2)

        layer_scores[layer] = LayerScore(
            layer=layer,
            applicable=True,
            weight=round(effective_weight, 4),
            score=rounded_score,
            findings_count=len(layer_findings),
        )
        weighted_total += effective_weight * clamped_score

    total_score = round(max(0.0, min(10.0, weighted_total)), 2)

    red_flag_findings = [f for f in findings if f.severity == Severity.RED_FLAG.value]
    if red_flag_findings:
        red_flag_triggered = True
        red_flag_reasons = tuple(
            dict.fromkeys(
                f"{f.rule_id}: {f.title} ({f.file_path}:{f.line})"
                if f.line is not None
                else f"{f.rule_id}: {f.title} ({f.file_path})"
                for f in red_flag_findings
            )
        )
        total_score = round(min(total_score, red_flag_cap), 2)
        verdict = Verdict.FAIL.value
    else:
        red_flag_triggered = False
        red_flag_reasons = ()
        if total_score >= pass_min:
            verdict = Verdict.PASS.value
        elif total_score >= conditional_min:
            verdict = Verdict.CONDITIONAL.value
        else:
            verdict = Verdict.FAIL.value

    unscanned_count = len(unscanned_files)
    total_files = scanned_files + unscanned_count
    coverage_ratio = round(scanned_files / total_files, 4) if total_files > 0 else 1.0

    remediations = tuple(
        dict.fromkeys(f.remediation for f in findings if f.remediation)
    )

    return AuditReport(
        schema_version=schema_version,
        generated_at=datetime.now(timezone.utc).isoformat(),
        target_name=target_name,
        mode=mode,
        scanned_files=scanned_files,
        unscanned_files=unscanned_count,
        coverage_ratio=coverage_ratio,
        unscanned_list=tuple(unscanned_files),
        layer_scores=layer_scores,
        red_flag_triggered=red_flag_triggered,
        red_flag_reasons=red_flag_reasons,
        total_score=total_score,
        verdict=verdict,
        findings=tuple(findings),
        remediations=remediations,
    )
