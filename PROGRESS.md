# PROGRESS — VNArmy_shield

## Wave 1 — Nền tảng Hợp đồng Dữ liệu & Kiểm kê 16 PDF (`PASS`)
- **Commit:** `978a92c`

## Wave 2 — Kho Tri thức 3 Tầng & Bộ Quy tắc SSOT (`PASS`)
- **Commit:** `2c4c48c`

## Wave 3 — Động cơ Lõi, Trình biên dịch Đa Agent & CLI (`PASS`)
- **Trạng thái:** Hoàn tất & đã qua Verification Gate (`reviewer` Neon Medium tái kiểm tra: `PASS`, 0 blocker sau khi sửa 2 blocker về đường dẫn adapter và `target_name` khi `audit .`).
- **Đã hoàn thành:**
  - `src/vnarmy_shield/registry.py` (kiểm định schema, SHA-256, chống chồng chéo, độ phủ 3 tầng, tra cứu ngoại tuyến, sinh `coverage-matrix.md`).
  - `src/vnarmy_shield/redaction.py`, `scanner.py`, `scorer.py`, `reporter.py` (động cơ Mức 2: quét read-only, phân loại `unscanned`, điểm 35/35/30 + chuẩn hóa `N/A`, Red Flag ≤ 3.0, ẩn danh hóa trích đoạn nhạy cảm).
  - `src/vnarmy_shield/compiler.py`, `templates/*.tmpl` (6 nền tảng Agent), `cli.py`, `__main__.py` (`validate`, `build-adapters`, `audit`, `lookup`).
- **Lệnh kiểm chứng gần nhất:** `python -m vnarmy_shield validate` (0 lỗi), `lookup`, E2E `audit` (clean 10.0 pass; red-flag 3.0 fail + redaction + unscanned), `compile_adapters` + `_validate_adapters` (6/6 pass).

## Việc kế tiếp
- **Wave 4:** Bộ kiểm thử toàn diện `tests/` (100% dữ liệu giả lập), sinh trọn bộ `adapters/*` + `knowledge/coverage-matrix.md`, và hoàn thiện `README.md`, `docs/ARCHITECTURE.md`, `docs/EXTENDING.md`.
