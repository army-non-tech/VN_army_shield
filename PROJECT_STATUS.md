# PROJECT_STATUS — VN_army_shield

> Cập nhật gần nhất: `2026-12-24 09:57`

## 1. Ngay lúc này đang đứng ở đâu?
- **Nhánh / Mốc Git nền:** `main` @ `cd0ac20` (đã mở mã nguồn công khai theo giấy phép **MIT**, phát hành **Release `v0.1.0`** tại `https://github.com/army-non-tech/VN_army_shield`, bật Branch Protection yêu cầu CI Python 3.11 & 3.12).
- **Kho văn bản công khai (`corpus/raw/`):** **18 văn bản** (14 `canonical: true` phủ đủ 3 tầng + 4 `deferred` gồm `1308/QĐ-TTg`, `476/QĐ-TTg`, `181/2026/TT-BQP`, `194/2026/TT-BQP`; 1 tệp `TT34.2026BQP.pdf` loại trừ ở `corpus/excluded/`). **0 tệp `.pdf`** bị đưa vào Git.
- **Các phân hệ đã hoàn thiện & gia cố bảo mật:**
  - Động cơ lõi `src/vnarmy_shield/` (`registry.py`, `corpus_sync.py`, `compiler.py`, `scanner.py`, `scorer.py`, `redaction.py`, `reporter.py`, `cli.py`).
  - **7 gói đầu ra Mức 1 biên dịch tự động:** 6 adapter trong `adapters/*` + 1 tệp chia sẻ độc lập `SKILL.md` ở thư mục gốc (cài nhanh 30 giây cho Gemini Gems, Claude, ChatGPT, Antigravity, Codex).
  - Công cụ cập nhật PDF 1-click ngoại tuyến `cap_nhat_van_ban.bat` + bảng danh mục sắp xếp theo ngày ban hành `corpus/raw/DANH_MUC_VAN_BAN.md`.
- **Kiểm chứng gần nhất:** CI run `51076419112` xanh 100% (`30/30 passed`) ở mốc trước; sau bổ sung `corpus_sync.py`, `SKILL.md` và 3 văn bản mới cần chạy lại `validate --check-adapters` và `pytest -v` (31 test) trước khi đẩy GitHub.

## 2. Đang kẹt gì / Rủi ro gì?
- **Không có blocker kỹ thuật.**
- **Lưu ý môi trường phiên cũ:** Thư mục cục bộ vừa đổi tên sang `VN_army_shield`, cần chạy lệnh kiểm chứng/git tại đúng thư mục gốc repo (hoặc mở phiên mới trong workspace `VN_army_shield`).
- **Ghi chú dữ liệu:** 10/14 văn bản `canonical` là bản PDF scan (`text_extractable: false`); 3 văn bản mới (`476/QĐ-TTg`, `181/2026/TT-BQP`, `194/2026/TT-BQP`) đang tạm đặt `deferred` chờ duyệt phân tầng/quy tắc.

## 3. Bước kế tiếp phải làm gì?
1. Chạy kiểm chứng cuối (`python -m vnarmy_shield build-adapters`, `validate --check-adapters`, `pytest -v`), sau đó commit và đẩy lên `origin main` (kèm kiểm tra GitHub Actions CI xanh 2/2).
2. Quyết định xem có duyệt 3 văn bản mới (`476/QĐ-TTg`, `181/2026/TT-BQP`, `194/2026/TT-BQP`) từ `deferred` lên `effective` (`canonical: true`) và bổ sung trích yếu vào `knowledge/layers/` hay không.
3. (Tùy chọn) Tạo Release `v0.1.1` hoặc `v0.2.0` trên GitHub để cộng đồng tải nhanh bản có sẵn `SKILL.md` và `cap_nhat_van_ban.bat`.
