# PROGRESS — VNArmy_shield

## Wave 1 — Nền tảng Hợp đồng Dữ liệu & Kiểm kê 16 PDF (`PASS`)
- **Trạng thái:** Hoàn tất & đã qua Verification Gate (`reviewer` Neon Medium: `PASS`, 0 blocker).
- **Đã hoàn thành:**
  - Thiết lập `pyproject.toml`, `.gitignore`, `CONSTRAINTS.md`, `src/vnarmy_shield/__init__.py`, `src/vnarmy_shield/models.py`.
  - Tạo 5 JSON Schema Draft 2020-12 tại `registry/schemas/`.
  - Tổ chức bảo toàn 16 tệp PDF công khai gốc vào `corpus/raw/` (15 tệp) và `corpus/excluded/` (`TT34.2026BQP.pdf`), đối chiếu 16/16 mã `SHA-256`.
  - Lập `registry/documents.yaml` (14 `accepted`, 1 `deferred`) và `registry/curation-decisions.yaml` (16/16 biên bản 4 cổng).
- **Lệnh kiểm chứng gần nhất:** `Draft202012Validator` (0 errors cho cả 2 YAML) + `16/16 SHA-256 verified` + `git ls-files "*.pdf"` = rỗng.

## Việc kế tiếp
- **Wave 2:** Biên soạn 3 tệp trích yếu tầng `knowledge/layers/01..03-*.md` và 3 tệp quy tắc lõi `rules/*.yaml`.
