"""Tests for multi-agent adapter compiler and offline CLI commands."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from vnarmy_shield.compiler import ADAPTER_TARGETS, compile_adapters, count_words


def _run_cli(repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["PYTHONPATH"] = str(repo_root / "src")
    env["PYTHONIOENCODING"] = "utf-8"
    return subprocess.run(
        [sys.executable, "-m", "vnarmy_shield", *args],
        cwd=str(repo_root),
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def test_compile_adapters_outputs_six_targets_within_word_limits(
    repo_root: Path, tmp_path: Path
) -> None:
    stats = compile_adapters(repo_root, output_root=tmp_path, write_coverage=True)
    expected_names = {t["name"] for t in ADAPTER_TARGETS}
    assert set(stats.keys()) == expected_names
    assert len(stats) == 6

    for target in ADAPTER_TARGETS:
        out_file = tmp_path / target["output"]
        assert out_file.is_file(), f"Missing compiled adapter: {out_file}"
        words = count_words(out_file.read_text(encoding="utf-8"))
        max_limit = 1000 if target["variant"] == "compact" else 2500
        assert words <= max_limit, f"{target['name']} exceeded limit: {words} > {max_limit}"

    # Verify ChatGPT web adapter explicitly notes degraded offline scanning capability
    chatgpt_text = (tmp_path / "adapters" / "chatgpt" / "custom-instructions.md").read_text(
        encoding="utf-8"
    )
    assert "suy giảm an toàn" in chatgpt_text.lower()
    assert "không thể chạy trực tiếp bộ kiểm tra cục bộ ngoại tuyến" in chatgpt_text.lower()
    assert (tmp_path / "knowledge" / "coverage-matrix.md").is_file()


def test_cli_validate_and_lookup(repo_root: Path) -> None:
    has_local_pdfs = any((repo_root / "corpus" / "raw").glob("*.pdf"))
    validate_args = ["validate", "--repo-root", str(repo_root), "--check-adapters"]
    if not has_local_pdfs:
        validate_args.append("--no-sha256")
    val_proc = _run_cli(repo_root, *validate_args)
    assert val_proc.returncode == 0, val_proc.stderr + val_proc.stdout
    assert "[OK]" in val_proc.stdout

    lookup_proc = _run_cli(
        repo_root,
        "lookup",
        "--repo-root",
        str(repo_root),
        "--layer",
        "security_regulations",
        "--status",
        "effective",
        "--query",
        "117/2025",
    )
    assert lookup_proc.returncode == 0, lookup_proc.stderr + lookup_proc.stdout
    assert "vn-luat-117-2025" in lookup_proc.stdout


def test_cli_audit_clean_and_repo_json(repo_root: Path, fixtures_dir: Path) -> None:
    clean_dir = fixtures_dir / "sample_clean_project"
    proc = _run_cli(
        repo_root,
        "audit",
        str(clean_dir),
        "--repo-root",
        str(repo_root),
        "--format",
        "json",
    )
    assert proc.returncode == 0, proc.stderr
    payload = json.loads(proc.stdout)
    assert payload["total_score"] == 10.0
    assert payload["verdict"] == "pass"
    assert payload["red_flag_triggered"] is False

    # Smoke test `audit .` runs cleanly on the repository itself
    repo_proc = _run_cli(repo_root, "audit", ".", "--repo-root", str(repo_root))
    assert repo_proc.returncode == 0, repo_proc.stderr
    assert "Báo cáo thẩm định Mức 2" in repo_proc.stdout


def test_cli_audit_save_report_redacts_secrets(
    repo_root: Path, fixtures_dir: Path, tmp_path: Path
) -> None:
    redflag_dir = fixtures_dir / "sample_redflag_project"
    md_report = tmp_path / "audit-report.md"
    json_report = tmp_path / "audit-report.json"

    proc_md = _run_cli(
        repo_root,
        "audit",
        str(redflag_dir),
        "--repo-root",
        str(repo_root),
        "--format",
        "markdown",
        "--save-report",
        str(md_report),
    )
    assert proc_md.returncode == 0, proc_md.stderr
    assert md_report.is_file()
    md_text = md_report.read_text(encoding="utf-8")
    assert "sk-fake00000000000000000000" not in md_text
    assert "012345678901" not in md_text
    assert "REDACTED" in md_text

    proc_json = _run_cli(
        repo_root,
        "audit",
        str(redflag_dir),
        "--repo-root",
        str(repo_root),
        "--format",
        "json",
        "--save-report",
        str(json_report),
    )
    assert proc_json.returncode == 0, proc_json.stderr
    assert json_report.is_file()
    json_text = json_report.read_text(encoding="utf-8")
    assert "sk-fake00000000000000000000" not in json_text
    assert "012345678901" not in json_text
    data = json.loads(json_text)
    assert data["red_flag_triggered"] is True
    assert data["total_score"] <= 3.0
    assert data["verdict"] == "fail"


def test_cli_invalid_arguments_return_exit_code_1(
    repo_root: Path, tmp_path: Path
) -> None:
    missing_target = _run_cli(
        repo_root, "audit", str(tmp_path / "no-such-dir"), "--repo-root", str(repo_root)
    )
    assert missing_target.returncode == 1

    empty_target = _run_cli(repo_root, "audit", "   ", "--repo-root", str(repo_root))
    assert empty_target.returncode == 1

    missing_repo = _run_cli(repo_root, "validate", "--repo-root", str(tmp_path / "no-repo"))
    assert missing_repo.returncode == 1

    empty_save = _run_cli(
        repo_root,
        "audit",
        str(repo_root / "CONSTRAINTS.md"),
        "--repo-root",
        str(repo_root),
        "--save-report",
        "   ",
    )
    assert empty_save.returncode == 1
