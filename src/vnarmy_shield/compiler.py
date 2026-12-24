"""Multi-agent adapter compiler for VN_army_shield (Level 1 templates only)."""

from __future__ import annotations

from pathlib import Path
from string import Template
from typing import Any

import yaml

ADAPTER_TARGETS: tuple[dict[str, str], ...] = (
    {
        "name": "claude",
        "template": "claude.md.tmpl",
        "output": "adapters/claude/CLAUDE.md",
        "variant": "standard",
    },
    {
        "name": "gemini",
        "template": "gemini.md.tmpl",
        "output": "adapters/gemini/GEMINI.md",
        "variant": "standard",
    },
    {
        "name": "antigravity",
        "template": "antigravity.md.tmpl",
        "output": "adapters/antigravity/SKILL.md",
        "variant": "standard",
    },
    {
        "name": "codex",
        "template": "codex.md.tmpl",
        "output": "adapters/codex/AGENTS.md",
        "variant": "standard",
    },
    {
        "name": "chatgpt",
        "template": "chatgpt.md.tmpl",
        "output": "adapters/chatgpt/custom-instructions.md",
        "variant": "compact",
    },
    {
        "name": "generic",
        "template": "generic.md.tmpl",
        "output": "adapters/generic/shield-compact.md",
        "variant": "compact",
    },
    {
        "name": "skill",
        "template": "skill.md.tmpl",
        "output": "SKILL.md",
        "variant": "standard",
    },
)

TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"


def count_words(text: str) -> int:
    """Count whitespace-separated tokens (words) in rendered text."""
    return len(text.split())


def _load_yaml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(f"Missing required config file: {path}")
    with path.open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"Expected YAML mapping in {path}")
    return data


def _build_context(
    core_shield: dict[str, Any],
    scoring_policy: dict[str, Any],
    documents_data: dict[str, Any],
) -> tuple[dict[str, str], int, int]:
    word_limits = core_shield.get("word_limits", {})
    compact_max = int(word_limits.get("compact_max", 1000))
    standard_max = int(word_limits.get("standard_max", 2500))
    if compact_max <= 0 or standard_max <= 0:
        raise ValueError("word_limits values must be positive integers")

    level1 = core_shield.get("level1", {})
    rules = level1.get("rules", [])
    red_flags = level1.get("red_flags", [])
    standard_warnings = level1.get("standard_warnings", [])
    escalation_prompt = str(level1.get("escalation_prompt", "")).strip()

    rf_compact_lines: list[str] = []
    rf_standard_lines: list[str] = []
    for rf in red_flags:
        triggers = ", ".join(str(t) for t in rf.get("triggers", []))
        rf_compact_lines.append(f"- **{rf['id']} — {rf['title']}:** {triggers}.")
        rf_standard_lines.append(
            f"- **{rf['id']} (`{rf['rule_ref']}`) — {rf['title']}**\n"
            f"  - Dấu hiệu: {triggers}.\n"
            f"  - Hành động: `{rf['action']}`. Ngoại lệ: {rf['override_policy']}"
        )

    sw_compact_lines: list[str] = []
    sw_standard_lines: list[str] = []
    for sw in standard_warnings:
        sw_compact_lines.append(f"- **{sw['id']} — {sw['title']}:** {sw['trigger']}")
        sw_standard_lines.append(
            f"- **{sw['id']} (`{sw['rule_ref']}`) — {sw['title']}:** {sw['trigger']} "
            f"({sw['override_policy']})"
        )

    rule_lines: list[str] = []
    for rule in rules:
        citations = ", ".join(f"`{c['doc_id']}`" for c in rule.get("legal_citations", []))
        rule_lines.append(
            f"- **{rule['id']}** (`{rule['layer']}`, `{rule['severity']}`): "
            f"{rule['title']} — {rule['summary']} (Căn cứ: {citations})"
        )

    weights = scoring_policy.get("layer_weights", {})
    thresholds = scoring_policy.get("thresholds", {})
    cap = scoring_policy.get("red_flag_score_cap", 3.0)
    rebalance = scoring_policy.get("na_layer_rebalance", True)
    scoring_summary = (
        f"- Trọng số 3 tầng: Hạ tầng kỹ thuật **{int(round(float(weights.get('technical_infrastructure', 0.35)) * 100))}%**, "
        f"Quản trị dữ liệu **{int(round(float(weights.get('data_governance', 0.35)) * 100))}%**, "
        f"Quy định an ninh **{int(round(float(weights.get('security_regulations', 0.30)) * 100))}%**"
        f"{' (tự chuẩn hóa lại nếu có tầng N/A).' if rebalance else '.'}\n"
        f"- Ngưỡng xếp loại: `pass` ≥ **{thresholds.get('pass_min', 8.5)}**, "
        f"`conditional` ≥ **{thresholds.get('conditional_min', 6.0)}**, "
        f"`fail` < **{thresholds.get('conditional_min', 6.0)}**.\n"
        f"- Điểm liệt (Red Flag): tự động khống chế tổng điểm ≤ **{cap}/10** và xếp loại `fail`."
    )

    layers = documents_data.get("layers", [])
    docs = documents_data.get("documents", [])
    layer_names = {str(layer["id"]): str(layer["name_vi"]) for layer in layers}
    counts: dict[str, int] = {str(layer["id"]): 0 for layer in layers}
    doc_numbers_by_layer: dict[str, list[str]] = {str(layer["id"]): [] for layer in layers}
    for doc in docs:
        primary = str(doc.get("primary_layer", ""))
        status = str(doc.get("status", ""))
        canonical = bool(doc.get("canonical", False))
        if primary in counts and status in {"effective", "amended"} and canonical:
            counts[primary] += 1
            doc_numbers_by_layer[primary].append(f"`{doc['number']}`")

    count_parts = [
        f"{layer_names.get(lid, lid)}: **{cnt}**" for lid, cnt in counts.items()
    ]
    layer_counts_summary = "Độ phủ văn bản chuẩn hiện hành: " + " | ".join(count_parts) + "."

    index_lines = [
        f"- **{layer_names.get(lid, lid)}:** " + ", ".join(nums)
        for lid, nums in doc_numbers_by_layer.items()
        if nums
    ]

    context = {
        "schema_version": str(core_shield.get("schema_version", "1.0")),
        "compact_max": str(compact_max),
        "standard_max": str(standard_max),
        "red_flags_compact": "\n".join(rf_compact_lines),
        "red_flags_standard": "\n".join(rf_standard_lines),
        "standard_warnings_compact": "\n".join(sw_compact_lines),
        "standard_warnings_standard": "\n".join(sw_standard_lines),
        "rules_standard": "\n".join(rule_lines),
        "escalation_prompt": escalation_prompt,
        "scoring_summary": scoring_summary,
        "layer_counts_summary": layer_counts_summary,
        "doc_index_compact": "\n".join(index_lines),
    }
    return context, compact_max, standard_max


def compile_adapters(
    repo_root: Path,
    output_root: Path | None = None,
    write_coverage: bool = True,
) -> dict[str, dict[str, Any]]:
    """Compile Level-1 adapter files from core rules, scoring policy, and registry metadata.

    Only reads rules/core-shield.yaml, rules/scoring-policy.yaml, and registry/documents.yaml.
    Never loads full legal document text into Level-1 outputs.
    """
    repo_root = Path(repo_root).resolve()
    target_root = Path(output_root).resolve() if output_root is not None else repo_root

    core_shield = _load_yaml(repo_root / "rules" / "core-shield.yaml")
    scoring_policy = _load_yaml(repo_root / "rules" / "scoring-policy.yaml")
    documents_data = _load_yaml(repo_root / "registry" / "documents.yaml")

    context, compact_max, standard_max = _build_context(
        core_shield, scoring_policy, documents_data
    )

    stats: dict[str, dict[str, Any]] = {}
    for target in ADAPTER_TARGETS:
        name = target["name"]
        variant = target["variant"]
        limit = compact_max if variant == "compact" else standard_max
        template_path = TEMPLATES_DIR / target["template"]
        raw_template = template_path.read_text(encoding="utf-8")
        rendered = Template(raw_template).substitute(context).strip() + "\n"
        words = count_words(rendered)
        if words > limit:
            raise ValueError(
                f"Adapter '{name}' ({variant}) exceeds word limit: {words} > {limit}"
            )

        out_path = target_root / target["output"]
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered, encoding="utf-8")

        stats[name] = {
            "path": target["output"],
            "variant": variant,
            "words": words,
            "limit": limit,
        }

    if write_coverage:
        from vnarmy_shield.registry import render_coverage_matrix

        coverage_md = render_coverage_matrix(repo_root)
        coverage_path = target_root / "knowledge" / "coverage-matrix.md"
        coverage_path.parent.mkdir(parents=True, exist_ok=True)
        coverage_path.write_text(coverage_md, encoding="utf-8")

    return stats
