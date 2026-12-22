"""Report serialization (JSON matching schema and Vietnamese Markdown)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from vnarmy_shield.models import LAYERS, AuditReport, Verdict
from vnarmy_shield.redaction import redact_text

_LAYER_LABELS_VI: dict[str, str] = {
    "technical_infrastructure": "Hạ tầng kỹ thuật",
    "data_governance": "Quản trị dữ liệu",
    "security_regulations": "Quy định an ninh",
}

_VERDICT_LABELS_VI: dict[str, str] = {
    Verdict.PASS.value: "Đạt chuẩn an toàn",
    Verdict.CONDITIONAL.value: "Đạt có điều kiện — Cần khắc phục",
    Verdict.FAIL.value: "Không đạt",
}


def report_to_dict(
    report: AuditReport,
    redaction_patterns: list[str] | None = None,
) -> dict[str, Any]:
    """Convert AuditReport to a JSON-serializable dict matching audit-report.schema.json."""
    return {
        "schema_version": report.schema_version,
        "generated_at": report.generated_at,
        "target_name": report.target_name,
        "mode": report.mode,
        "coverage": {
            "scanned_files": int(report.scanned_files),
            "unscanned_files": int(report.unscanned_files),
            "coverage_ratio": float(report.coverage_ratio),
            "unscanned_list": [
                {"path": item.path, "reason": item.reason}
                for item in report.unscanned_list
            ],
        },
        "layer_scores": {
            layer: {
                "layer": ls.layer,
                "applicable": bool(ls.applicable),
                "weight": float(ls.weight),
                "score": float(ls.score) if ls.score is not None else None,
                "findings_count": int(ls.findings_count),
            }
            for layer in LAYERS
            for ls in (report.layer_scores[layer],)
        },
        "red_flag_triggered": bool(report.red_flag_triggered),
        "red_flag_reasons": [
            redact_text(reason, redaction_patterns)
            for reason in report.red_flag_reasons
        ],
        "total_score": float(report.total_score),
        "verdict": report.verdict,
        "findings": [
            {
                "rule_id": f.rule_id,
                "layer": f.layer,
                "severity": f.severity,
                "title": f.title,
                "file_path": f.file_path,
                "line": f.line,
                "excerpt": redact_text(f.excerpt, redaction_patterns),
                "legal_citations": [
                    {
                        "doc_id": c.doc_id,
                        "article": c.article,
                        "clause": c.clause,
                        "note": c.note,
                    }
                    for c in f.legal_citations
                ],
                "remediation": f.remediation,
            }
            for f in report.findings
        ],
        "remediations": list(report.remediations),
    }


def render_markdown(
    report: AuditReport,
    redaction_patterns: list[str] | None = None,
) -> str:
    """Render a concise Vietnamese Markdown report with redacted excerpts."""
    verdict_label = _VERDICT_LABELS_VI.get(report.verdict, report.verdict)
    red_flag_status = "ĐỎ (KÍCH HOẠT)" if report.red_flag_triggered else "Không"

    lines: list[str] = [
        f"# Báo cáo thẩm định Mức 2 — {report.target_name}",
        "",
        f"- **Phiên bản schema:** `{report.schema_version}`",
        f"- **Thời điểm tạo:** `{report.generated_at}`",
        f"- **Chế độ quét:** `{report.mode}`",
        f"- **Tổng điểm (thang 10):** **{report.total_score:.2f} / 10.00**",
        f"- **Xếp loại:** **{verdict_label}** (`{report.verdict}`)",
        f"- **Cờ điểm liệt (Red Flag):** **{red_flag_status}**",
        "",
    ]

    if report.red_flag_triggered and report.red_flag_reasons:
        lines.append("## Cảnh báo Đỏ (Red Flag)")
        lines.append("")
        for reason in report.red_flag_reasons:
            lines.append(f"- {redact_text(reason, redaction_patterns)}")
        lines.append("")

    lines.extend(
        [
            "## Bảng điểm 3 tầng",
            "",
            "| Tầng bảo mật | Trạng thái | Trọng số | Điểm (/10) | Số phát hiện |",
            "| --- | --- | ---: | ---: | ---: |",
        ]
    )
    for layer in LAYERS:
        ls = report.layer_scores[layer]
        label = _LAYER_LABELS_VI.get(layer, layer)
        if ls.applicable and ls.score is not None:
            status = "Áp dụng"
            score_str = f"{ls.score:.2f}"
            weight_str = f"{ls.weight * 100:.1f}%"
        else:
            status = "N/A"
            score_str = "N/A"
            weight_str = "0.0%"
        lines.append(
            f"| {label} (`{layer}`) | {status} | {weight_str} | {score_str} | {ls.findings_count} |"
        )
    lines.append("")

    coverage_pct = report.coverage_ratio * 100.0
    lines.extend(
        [
            "## Độ bao phủ quét",
            "",
            f"- **Tệp đã quét:** {report.scanned_files}",
            f"- **Tệp chưa kiểm tra được (Unscanned):** {report.unscanned_files}",
            f"- **Tỷ lệ bao phủ:** {coverage_pct:.2f}%",
            "",
        ]
    )
    if report.unscanned_list:
        lines.append("### Danh sách tệp chưa kiểm tra được")
        lines.append("")
        lines.append("| Đường dẫn | Lý do |")
        lines.append("| --- | --- |")
        for item in report.unscanned_list:
            lines.append(f"| `{item.path}` | `{item.reason}` |")
        lines.append("")

    lines.append("## Danh sách phát hiện")
    lines.append("")
    if not report.findings:
        lines.append("Không ghi nhận phát hiện vi phạm trong các tệp đã quét.")
        lines.append("")
    else:
        for idx, f in enumerate(report.findings, start=1):
            location = f"{f.file_path}:{f.line}" if f.line is not None else f.file_path
            safe_excerpt = redact_text(f.excerpt, redaction_patterns)
            lines.append(
                f"### {idx}. [{f.severity.upper()}] {f.rule_id} — {f.title}"
            )
            lines.append("")
            lines.append(f"- **Tầng:** `{f.layer}`")
            lines.append(f"- **Vị trí:** `{location}`")
            lines.append(f"- **Trích đoạn (đã ẩn danh):** `{safe_excerpt}`")
            if f.legal_citations:
                lines.append("- **Dẫn chiếu pháp lý:**")
                for c in f.legal_citations:
                    clause_part = f", {c.clause}" if c.clause else ""
                    note_part = f" — {c.note}" if c.note else ""
                    lines.append(
                        f"  - `{c.doc_id}`: {c.article}{clause_part}{note_part}"
                    )
            lines.append(f"- **Khắc phục:** {f.remediation}")
            lines.append("")

    lines.append("## Gợi ý cải thiện ưu tiên")
    lines.append("")
    if not report.remediations:
        lines.append("Không có khuyến nghị bổ sung.")
    else:
        for rec in report.remediations:
            lines.append(f"- {rec}")
    lines.append("")

    return "\n".join(lines)


def save_report(
    report: AuditReport,
    output_path: Path,
    fmt: str = "markdown",
    redaction_patterns: list[str] | None = None,
) -> Path:
    """Write audit report to UTF-8 file in 'markdown' or 'json' format."""
    target = Path(output_path)
    if target.is_symlink():
        raise ValueError(f"Refusing to write audit report through symlink: {output_path}")
    if target.exists() and target.is_dir():
        raise ValueError(f"Report output path is an existing directory: {output_path}")
    normalized_fmt = fmt.lower()
    if normalized_fmt not in {"markdown", "json"}:
        raise ValueError(f"Unsupported report format: {fmt}")

    target.parent.mkdir(parents=True, exist_ok=True)
    if normalized_fmt == "markdown":
        content = render_markdown(report, redaction_patterns=redaction_patterns)
    else:
        payload = report_to_dict(report, redaction_patterns=redaction_patterns)
        content = json.dumps(payload, ensure_ascii=False, indent=2)

    target.write_text(content, encoding="utf-8")
    return target
