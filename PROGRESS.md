# PROGRESS — VN_army_shield

## Phiên 2026-12-24 09:57 — Đồng bộ PDF 1-click cục bộ, đóng gói `SKILL.md` độc lập & nạp 3 văn bản mới
- **Nhánh / Mốc Git nền:** `main` @ `cd0ac20`
- **Đã thực hiện:**
  - Tạo module `src/vnarmy_shield/corpus_sync.py` + lệnh CLI `sync-corpus` (`src/vnarmy_shield/cli.py`) và tệp thực thi 1-click `cap_nhat_van_ban.bat` (chạy hoàn toàn Offline-First, không tự động `git commit` / `git push`).
  - Sinh và chuẩn hóa danh mục `corpus/raw/DANH_MUC_VAN_BAN.md` (4 cột `STT | Số/Ký hiệu | Ngày ban hành | Trích yếu`, sắp xếp tăng dần theo ngày ban hành, tổng **18 văn bản**).
  - Nạp và đối chiếu trực tiếp ảnh trang 1 của 3 văn bản PDF công khai mới (`476/QĐ-TTg`, `181/2026/TT-BQP`, `194/2026/TT-BQP`) ở trạng thái tạm chờ `deferred` (`canonical: false`) trong `registry/documents.yaml` và `registry/curation-decisions.yaml`; nâng cấp parser `corpus_sync.py` tránh bắt nhầm số luật ở mục *"Căn cứ"*.
  - Đóng gói tệp `SKILL.md` độc lập 1-file ở thư mục gốc (từ `src/vnarmy_shield/templates/skill.md.tmpl`, đăng ký vào `src/vnarmy_shield/compiler.py`) phục vụ chia sẻ và cài nhanh cho Gemini Gems, Claude Projects, ChatGPT, Antigravity và Codex.
  - Cập nhật `README.md`, `docs/ARCHITECTURE.md`, `PROJECT_STATUS.md` và bổ sung test `test_sync_raw_corpus_registers_new_pdf_and_sorts_catalog` (`tests/test_registry.py`), cập nhật kiểm tra 7 đích biên dịch (`tests/test_compiler_cli.py`).
- **Kiểm chứng thực tế:**
  - Người dùng đã chạy thử `cap_nhat_van_ban.bat` thành công cục bộ (phát hiện 3 PDF mới, sinh `DANH_MUC_VAN_BAN.md` & `knowledge/coverage-matrix.md`, pass `validate`).
  - Sau lần chỉnh sửa cuối (`SKILL.md`, chuẩn hóa metadata 3 văn bản mới, `corpus_sync.py`): *Chưa chạy lại `pytest -v` và `validate --check-adapters` từ terminal của phiên chat này* do thư mục workspace vừa đổi tên sang `VN_army_shield` — cần chạy kiểm chứng trước khi commit/push.
- **Tồn đọng / Chuyển tiếp:**
  - Chạy kiểm chứng cuối (`cap_nhat_van_ban.bat` + `pytest -v`), commit và đẩy lên GitHub.
  - Xem xét duyệt 3 văn bản mới (`476/QĐ-TTg`, `181/2026/TT-BQP`, `194/2026/TT-BQP`) chuyển từ `deferred` sang `effective` (`canonical: true`) nếu cần đưa vào bộ quy tắc bắt buộc.

## Tổng trạng thái: HOÀN TẤT (4/4 Wave `PASS` Verification Gate, đã phát hành `v0.1.0`)

- **Wave 1 (`978a92c`):** Nền tảng gói `vnarmy_shield`, 5 JSON Schema Draft 2020-12, `models.py`, `.gitignore`, `CONSTRAINTS.md`, tổ chức 16 PDF công khai (`corpus/raw/` & `corpus/excluded/`) kèm `SHA-256`, `registry/documents.yaml` & `registry/curation-decisions.yaml`.
- **Wave 2 (`2c4c48c`):** 3 tệp trích yếu tầng `knowledge/layers/01..03-*.md` (32 mục `KB-`, phủ 14/14 văn bản `accepted`) và 3 tệp SSOT quy tắc `rules/core-shield.yaml`, `rules/audit-checks.yaml`, `rules/scoring-policy.yaml`.
- **Wave 3 (`8a435d5`):** Động cơ lõi `src/vnarmy_shield/` (`registry.py`, `redaction.py`, `scanner.py`, `scorer.py`, `reporter.py`, `compiler.py`, 6 `templates/*.tmpl`, `cli.py`, `__main__.py`).
- **Wave 4 (Hoàn tất):**
  - Bộ test `pytest` ngoại tuyến (100% dữ liệu giả lập): **26/26 passed**.
  - Sinh tự động 6 gói Tấm khiên đa Agent (`adapters/*`) + `knowledge/coverage-matrix.md`.
  - Hoàn thiện tài liệu `README.md`, `docs/ARCHITECTURE.md`, `docs/EXTENDING.md`.
  - Verification Gate tổng thể (`reviewer` độc lập Neon Medium): **`PASS`** (0 blocker).

## Lệnh kiểm chứng gần nhất
- `$env:PYTHONPATH="src"; pytest -v` → **26 passed** (0 failed, 0 skipped).
- `$env:PYTHONPATH="src"; python -m vnarmy_shield validate --check-adapters` → **`[OK] Kho VN_army_shield hợp lệ (0 lỗi).`**
- `git ls-files "*.pdf"` → trống (16 tệp PDF gốc bảo toàn cục bộ, không làm phình Git repo).
