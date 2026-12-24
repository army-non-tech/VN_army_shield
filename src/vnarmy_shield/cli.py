"""Command-line interface for VN_army_shield (Offline-First)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from vnarmy_shield import compiler
from vnarmy_shield.models import LAYERS


def _extract_redaction_patterns(scoring_policy: dict[str, Any]) -> list[str] | None:
    raw = scoring_policy.get("redaction_patterns")
    if not raw:
        return None
    patterns: list[str] = []
    for item in raw:
        if isinstance(item, dict) and item.get("pattern"):
            patterns.append(str(item["pattern"]))
        elif isinstance(item, str) and item:
            patterns.append(item)
    return patterns or None


def _cmd_validate(args: argparse.Namespace) -> int:
    from vnarmy_shield import registry

    repo_root = Path(args.repo_root)
    if not repo_root.exists():
        print(f"[ERROR] Thư mục repo không tồn tại: {repo_root}", file=sys.stderr)
        return 1

    errors = registry.validate_repository(
        repo_root,
        check_sha256=not args.no_sha256,
        check_adapters=args.check_adapters,
    )
    if errors:
        print(f"[FAIL] Phát hiện {len(errors)} lỗi kiểm tra:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("[OK] Kho VN_army_shield hợp lệ (0 lỗi).")
    return 0


def _cmd_build_adapters(args: argparse.Namespace) -> int:
    repo_root = Path(args.repo_root)
    output_dir = Path(args.output_dir) if args.output_dir else None
    try:
        stats = compiler.compile_adapters(
            repo_root,
            output_root=output_dir,
            write_coverage=not args.no_coverage,
        )
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"[ERROR] Không thể biên dịch adapter: {exc}", file=sys.stderr)
        return 1

    print(f"{'Adapter':<14} {'Variant':<10} {'Words':>6} / {'Limit':<6} Path")
    print("-" * 72)
    for name, info in stats.items():
        print(
            f"{name:<14} {info['variant']:<10} {info['words']:>6} / {info['limit']:<6} {info['path']}"
        )
    return 0


def _cmd_audit(args: argparse.Namespace) -> int:
    from vnarmy_shield import registry, reporter, scanner, scorer

    target_raw = (args.target_path or "").strip()
    if not target_raw:
        print("[ERROR] Đường dẫn target_path không được để trống.", file=sys.stderr)
        return 1

    target_path = Path(target_raw)
    if not target_path.exists():
        print(f"[ERROR] Đường dẫn mục tiêu không tồn tại: {target_path}", file=sys.stderr)
        return 1

    if args.save_report is not None and not str(args.save_report).strip():
        print("[ERROR] Đường dẫn --save-report không được để trống.", file=sys.stderr)
        return 1

    na_layers = set(args.na_layer or ())
    invalid_layers = sorted(na_layers - set(LAYERS))
    if invalid_layers:
        print(
            f"[ERROR] Tầng không hợp lệ: {', '.join(invalid_layers)}. Chọn trong: {', '.join(LAYERS)}",
            file=sys.stderr,
        )
        return 1

    repo_root = Path(args.repo_root)
    try:
        _, audit_rules, scoring_policy = registry.load_rules(repo_root)
        redaction_patterns = _extract_redaction_patterns(scoring_policy)

        findings, scanned_files, unscanned_files = scanner.scan_target(
            target_path,
            audit_rules,
            redaction_patterns=redaction_patterns,
        )
        target_name = target_path.resolve().name or "target"
        report = scorer.score_audit(
            target_name,
            findings,
            scanned_files,
            unscanned_files,
            scoring_policy,
            na_layers=na_layers or None,
        )
    except (FileNotFoundError, ValueError) as exc:
        print(f"[ERROR] Không thể thực hiện kiểm toán: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        payload = reporter.report_to_dict(report, redaction_patterns=redaction_patterns)
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(reporter.render_markdown(report, redaction_patterns=redaction_patterns))

    if args.save_report:
        try:
            saved = reporter.save_report(
                report,
                Path(args.save_report),
                fmt=args.format,
                redaction_patterns=redaction_patterns,
            )
        except (ValueError, OSError) as exc:
            print(f"[ERROR] Không thể lưu báo cáo: {exc}", file=sys.stderr)
            return 1
        print(f"\n[INFO] Đã lưu báo cáo: {saved}", file=sys.stderr)

    return 0


def _cmd_sync_corpus(args: argparse.Namespace) -> int:
    from vnarmy_shield import corpus_sync

    repo_root = Path(args.repo_root)
    if not repo_root.exists():
        print(f"[ERROR] Thư mục repo không tồn tại: {repo_root}", file=sys.stderr)
        return 1

    try:
        result = corpus_sync.sync_raw_corpus(repo_root)
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"[ERROR] Không thể đồng bộ corpus/raw: {exc}", file=sys.stderr)
        return 1

    print(
        f"[OK] Đã cập nhật danh mục: {result.catalog_path} ({result.total_catalog_items} văn bản)."
    )
    if result.added_docs:
        print(f"[INFO] Phát hiện {len(result.added_docs)} tệp PDF mới (đã đăng ký tạm ở trạng thái deferred):")
        for item in result.added_docs:
            print(f"  + {item}")
    else:
        print("[INFO] Không có tệp PDF mới trong corpus/raw/.")

    if result.changed_hash_files:
        print("[WARN] Phát hiện tệp PDF bị thay đổi nội dung (khác SHA-256 trong registry):")
        for item in result.changed_hash_files:
            print(f"  ! {item}")

    if result.classified_warnings:
        print(
            "[ALERT] CẢNH BÁO BẢO MẬT: Phát hiện từ khóa độ mật / lưu hành nội bộ trong tệp mới:"
        )
        for item in result.classified_warnings:
            print(f"  ! {item} (Vui lòng kiểm tra kỹ trước khi lưu trữ hoặc đẩy lên GitHub!)")

    return 0


def _cmd_lookup(args: argparse.Namespace) -> int:
    from vnarmy_shield import registry

    repo_root = Path(args.repo_root)
    if not repo_root.exists():
        print(f"[ERROR] Thư mục repo không tồn tại: {repo_root}", file=sys.stderr)
        return 1

    docs = registry.lookup_documents(
        repo_root,
        layer=args.layer,
        status=args.status,
        query=args.query,
    )
    if not docs:
        print("Không tìm thấy văn bản phù hợp.")
        return 0

    print(f"{'ID':<20} {'Số hiệu':<18} {'Tầng chính':<25} {'Trạng thái':<11} Tên văn bản")
    print("-" * 105)
    for doc in docs:
        print(
            f"{doc.id:<20} {doc.number:<18} {doc.primary_layer:<25} {doc.status:<11} {doc.title}"
        )
    print(f"\nTổng cộng: {len(docs)} văn bản.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vnarmy_shield",
        description="VN_army_shield — Kho lưu trữ & Tấm khiên bảo mật quân sự 2 mức (Offline-First).",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_val = subparsers.add_parser("validate", help="Kiểm tra tính hợp lệ của kho VN_army_shield.")
    p_val.add_argument("--repo-root", default=".", help="Đường dẫn gốc của repo (mặc định: .).")
    p_val.add_argument("--no-sha256", action="store_true", help="Bỏ qua kiểm tra SHA-256 tệp PDF.")
    p_val.add_argument(
        "--check-adapters", action="store_true", help="Kiểm tra thêm 6 tệp adapter trong adapters/."
    )
    p_val.set_defaults(func=_cmd_validate)

    p_build = subparsers.add_parser(
        "build-adapters", help="Biên dịch 6 bộ cấu hình AI Agent Mức 1 từ nguồn quy tắc lõi."
    )
    p_build.add_argument("--repo-root", default=".", help="Đường dẫn gốc của repo (mặc định: .).")
    p_build.add_argument(
        "--output-dir", default=None, help="Thư mục đích xuất adapter (mặc định: repo-root)."
    )
    p_build.add_argument(
        "--no-coverage",
        action="store_true",
        help="Không ghi tệp knowledge/coverage-matrix.md.",
    )
    p_build.set_defaults(func=_cmd_build_adapters)

    p_audit = subparsers.add_parser(
        "audit", help="Chạy thẩm định Mức 2 (read-only) trên một tệp hoặc thư mục dự án."
    )
    p_audit.add_argument("target_path", help="Đường dẫn tệp hoặc thư mục cần thẩm định.")
    p_audit.add_argument("--repo-root", default=".", help="Đường dẫn gốc của repo (mặc định: .).")
    p_audit.add_argument(
        "--na-layer",
        action="append",
        choices=LAYERS,
        default=None,
        help="Đánh dấu tầng bảo mật không áp dụng (N/A); có thể lặp lại.",
    )
    p_audit.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Định dạng báo cáo xuất ra (mặc định: markdown).",
    )
    p_audit.add_argument(
        "--save-report",
        default=None,
        help="Chỉ ghi tệp báo cáo khi truyền tham số này.",
    )
    p_audit.set_defaults(func=_cmd_audit)

    p_sync = subparsers.add_parser(
        "sync-corpus",
        help="Quét corpus/raw/*.pdf cục bộ, đăng ký PDF mới (deferred) và cập nhật DANH_MUC_VAN_BAN.md.",
    )
    p_sync.add_argument("--repo-root", default=".", help="Đường dẫn gốc của repo (mặc định: .).")
    p_sync.set_defaults(func=_cmd_sync_corpus)

    p_lookup = subparsers.add_parser(
        "lookup", help="Tra cứu ngoại tuyến danh mục văn bản theo tầng, trạng thái hoặc từ khóa."
    )
    p_lookup.add_argument("--repo-root", default=".", help="Đường dẫn gốc của repo (mặc định: .).")
    p_lookup.add_argument("--layer", choices=LAYERS, default=None, help="Lọc theo tầng bảo mật.")
    p_lookup.add_argument(
        "--status",
        choices=("effective", "amended", "superseded", "deferred"),
        default=None,
        help="Lọc theo trạng thái hiệu lực.",
    )
    p_lookup.add_argument("--query", default=None, help="Từ khóa tìm kiếm (không phân biệt hoa thường).")
    p_lookup.set_defaults(func=_cmd_lookup)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))
