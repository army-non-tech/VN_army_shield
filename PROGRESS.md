# PROGRESS — VNArmy_shield

## Wave 1 — Nền tảng Hợp đồng Dữ liệu & Kiểm kê 16 PDF (`PASS`)
- **Commit:** `978a92c`
- **Kết quả:** 5 JSON Schema Draft 2020-12, `models.py`, `.gitignore`, `CONSTRAINTS.md`, 16/16 PDF công khai tổ chức vào `corpus/raw/` & `corpus/excluded/` kèm `SHA-256`, `registry/documents.yaml` (14 `accepted` + 1 `deferred`) & `registry/curation-decisions.yaml` (16/16 biên bản).

## Wave 2 — Kho Tri thức 3 Tầng & Bộ Quy tắc SSOT (`PASS`)
- **Trạng thái:** Hoàn tất & đã qua Verification Gate (`reviewer` Neon Medium: `PASS`, 0 blocker).
- **Đã hoàn thành:**
  - `knowledge/layers/01-technical-infrastructure.md`, `02-data-governance.md`, `03-security-regulations.md` (32 mục `KB-L1/L2/L3`, phủ đủ 14/14 văn bản `accepted`, 100% ví dụ giả lập).
  - `rules/core-shield.yaml` (Mức 1), `rules/audit-checks.yaml` (18 quy tắc Mức 2, 45 regex an toàn), `rules/scoring-policy.yaml` (35/35/30, ngưỡng 8.5/6.0, Red Flag ≤ 3.0, 13 redaction patterns).
- **Lệnh kiểm chứng gần nhất:** `Draft202012Validator` (0 errors cho cả 3 tệp `rules/*.yaml`) + 45 regex & 13 redaction regex biên dịch sạch (< 50ms, 0 ReDoS) + 14/14 `doc_id` khớp chéo.

## Việc kế tiếp
- **Wave 3:** Cài đặt động cơ lõi `src/vnarmy_shield/` (`registry.py`, `redaction.py`, `scanner.py`, `scorer.py`, `reporter.py`, `compiler.py`, `templates/*`, `cli.py`, `__main__.py`).
