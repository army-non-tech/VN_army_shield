# VN_army_shield

> Là một người không chuyên về kỹ thuật bắt đầu tiếp cận công nghệ qua *vibe coding*, tôi nhận thấy rào cản lớn nhất khi ứng dụng AI là xác định ranh giới giữa dữ liệu thông thường với các phạm trù đặc thù của bí mật nhà nước và bí mật quân sự. **`VN_army_shield`** ra đời từ chính nhu cầu thực tiễn đó, nhằm phục vụ quá trình tự học, đổi mới sáng tạo của bản thân và chia sẻ hoàn toàn phi thương mại tới những người có cùng trăn trở. Kho lưu trữ này tổng hợp hệ thống văn bản quy phạm pháp luật công khai, chuyển hóa thành bộ quy tắc bảo mật hai mức và hoạt động ngoại tuyến (**Offline-First**) cho nhiều nền tảng AI Agent phổ biến. Toàn bộ dự án tuân thủ nguyên tắc chỉ dùng nguồn công khai chính thức cùng dữ liệu giả lập, tuyệt đối không chứa tài liệu mật hay thông tin nội bộ, tạo lớp phòng vệ chủ động ngay từ bước đầu tiếp cận công nghệ.

> [!IMPORTANT]
> Kho này **chỉ lưu trữ văn bản quy phạm pháp luật công khai** (nguồn Công báo / cổng thông tin điện tử chính thức) và **ví dụ giả lập**. Tuyệt đối không đưa tài liệu mật, quân số thật, số liệu tài chính thật, sơ đồ mạng/IP nội bộ thật hoặc dữ liệu cá nhân thật vào repo hoặc gửi lên dịch vụ AI trực tuyến.

## 1. Kiến trúc Tấm khiên 2 mức

| Mức | Vai trò | Context / Cơ chế | Quyền quyết định |
| --- | --- | --- | --- |
| **Mức 1 (Chạy ngầm)** | Phát hiện sớm dấu hiệu nhạy cảm / rủi ro bảo mật ngay trong hội thoại hoặc khi đọc tệp cục bộ. | Ngắn gọn (`compact` ≤ 1.000 từ, `standard` ≤ 2.500 từ); chỉ nạp từ `rules/core-shield.yaml`, không nạp toàn văn PDF. | Chỉ **cảnh báo**, **không tự ý quét toàn dự án**. Người dùng chọn **(1) Bỏ qua** (với Lằn ranh đỏ cần ghi rõ lý do là dữ liệu giả lập/văn bản công khai) hoặc **(2) Kích hoạt Mức 2**. |
| **Mức 2 (Theo yêu cầu)** | Thẩm định chỉ đọc (`read-only`) toàn bộ tệp/thư mục dự án cục bộ bằng bộ **18 quy tắc** (`rules/audit-checks.yaml`). | Chấm điểm **thang 10** theo trọng số **35% / 35% / 30%**; tự chuẩn hóa nếu có tầng `N/A`; **Red Flag khống chế tổng điểm ≤ 3.0/10** và xếp loại `fail`. | Trích dẫn văn bản pháp luật liên quan, tự động che dữ liệu nhạy cảm (`[REDACTED]`) và đề xuất khắc phục. Chỉ ghi báo cáo ra đĩa khi truyền `--save-report`. |

## 2. Tổng hợp 3 tầng & 16 văn bản công khai

Kết quả sàng lọc 16 tệp PDF công khai qua 4 cổng kiểm soát (`registry/curation-decisions.yaml`): **14 `accepted` (`canonical: true`)**, **1 `deferred` (`canonical: false`)**, **1 `rejected` (ngoài phạm vi)**. Chi tiết đầy đủ và quan hệ thứ bậc xem tại [coverage-matrix.md](knowledge/coverage-matrix.md).

| Tầng bảo mật | Mã tầng | Trọng số Mức 2 | Số văn bản chuẩn (`canonical`) | Văn bản tiêu biểu |
| --- | --- | :---: | :---: | --- |
| **Hạ tầng kỹ thuật** | `technical_infrastructure` | **35%** | **4** | `116/2025/QH15`, `331/2026/NĐ-CP`, `343/2026/NĐ-CP`, `81/2025/TT-BQP` |
| **Quản trị dữ liệu** | `data_governance` | **35%** | **5** | `60/2024/QH15` (`amended`), `91/2025/QH15`, `356/2025/NĐ-CP`, `230/2026/TT-BQP`, `185/2026/TT-BQP` |
| **Quy định an ninh** | `security_regulations` | **30%** | **5** | `117/2025/QH15`, `63/2026/NĐ-CP`, `115/2026/TT-BQP`, `330/2026/NĐ-CP`, `2165/QĐ-TTg` |

- **Tạm hoãn (`deferred`, 1 văn bản):** `1308/QĐ-TTg` (`vn-qd-1308-2026`) — Chiến lược dữ liệu quốc gia giai đoạn 2026–2030, tầm nhìn 2045 (văn bản định hướng vĩ mô, chưa đưa vào bộ quy tắc bắt buộc giai đoạn 1).
- **Loại trừ (`rejected`, 1 văn bản):** `TT34.2026BQP.pdf` — lưu tại `corpus/excluded/` (nội dung sửa đổi điều lệ công tác bảo vệ môi trường, ngoài phạm vi 3 tầng bảo mật).

> [!NOTE]
> Có 10/14 văn bản chuẩn là bản PDF scan (`text_extractable: false`), đã được gắn cờ cảnh báo trong ma trận để đối chiếu OCR/nguyên văn khi kiểm toán chuyên sâu.

## 3. Cài đặt & kích hoạt nhanh cho 5 nền tảng AI Agent

> **Dùng nhanh cho Chatbot (1 tệp duy nhất — dễ gửi qua Zalo/Facebook):** Tải hoặc copy nội dung tệp **[SKILL.md](SKILL.md)** ở thư mục gốc để dán thẳng vào **Gemini Gems**, **Claude Projects**, **ChatGPT Custom GPT** hoặc cài vào **Antigravity / Codex**.

Tất cả gói cấu hình Mức 1 được biên dịch tự động vào thư mục `adapters/` và tệp gốc `SKILL.md` (đã kiểm soát giới hạn số từ):

| Nền tảng | Biến thể | Tệp adapter | Số từ / Giới hạn | Cách kích hoạt nhanh |
| --- | --- | --- | :---: | --- |
| **Claude** (Claude Code / Projects) | `standard` | [adapters/claude/CLAUDE.md](adapters/claude/CLAUDE.md) | 1.254 / 2.500 | Sao chép vào gốc dự án với tên `CLAUDE.md` hoặc dán vào *Project Instructions*. |
| **Gemini** (Gemini CLI / Gems) | `standard` | [adapters/gemini/GEMINI.md](adapters/gemini/GEMINI.md) | 1.230 / 2.500 | Sao chép vào gốc dự án với tên `GEMINI.md` hoặc nạp làm *System Instructions*. |
| **Antigravity** | `standard` | [adapters/antigravity/SKILL.md](adapters/antigravity/SKILL.md) | 1.270 / 2.500 | Đặt vào thư mục skill của Antigravity (ví dụ `<skills>/vnarmy-shield/SKILL.md`) để nạp theo ngữ cảnh. |
| **Codex** | `standard` | [adapters/codex/AGENTS.md](adapters/codex/AGENTS.md) | 1.211 / 2.500 | Sao chép vào gốc dự án với tên `AGENTS.md`. |
| **ChatGPT** (Custom Instructions) | `compact` | [adapters/chatgpt/custom-instructions.md](adapters/chatgpt/custom-instructions.md) | 767 / 1.000 | Dán nội dung vào *Custom Instructions* hoặc phần hướng dẫn của Custom GPT. |
| **Agent khác (dùng chung)** | `compact` | [adapters/generic/shield-compact.md](adapters/generic/shield-compact.md) | 663 / 1.000 | Dán vào system prompt của bất kỳ LLM/Agent cục bộ hoặc nội bộ nào. |

## 4. Cài đặt môi trường & các lệnh CLI ngoại tuyến

Yêu cầu: **Python >= 3.11**, phụ thuộc tối thiểu (`PyYAML>=6.0`, `jsonschema>=4.18`).

Chạy trực tiếp từ thư mục gốc repo (ví dụ trên Windows PowerShell):

```powershell
$env:PYTHONPATH = "src"

# 1. Kiểm tra toàn vẹn registry, JSON Schema, SHA-256 PDF và đồng bộ 6 adapter
python -m vnarmy_shield validate --check-adapters

# 2. Biên dịch lại 6 tệp adapter và knowledge/coverage-matrix.md từ nguồn lõi
python -m vnarmy_shield build-adapters

# 3. Tra cứu ngoại tuyến danh mục văn bản theo tầng, trạng thái hoặc từ khóa
python -m vnarmy_shield lookup --layer data_governance --status effective
python -m vnarmy_shield lookup --query "dữ liệu cá nhân"

# 4. Chạy thẩm định Mức 2 (chỉ đọc) trên một thư mục dự án giả lập
python -m vnarmy_shield audit ./sample-project --format markdown

# Xuất JSON và chủ động lưu báo cáo khi cần
python -m vnarmy_shield audit ./sample-project --na-layer security_regulations --format json --save-report ./audit-report.json
```

> Hoặc cài đặt gói ở chế độ phát triển (`pip install -e . --no-build-isolation`) rồi gọi trực tiếp lệnh `vnarmy-shield ...`.

## 5. Tài liệu liên quan

- Kiến trúc 4 lớp, luồng dữ liệu, 5 JSON Schema & mô hình chấm điểm: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
- Sổ tay bảo trì, thêm văn bản mới, quy tắc mới & nền tảng Agent mới: [docs/EXTENDING.md](docs/EXTENDING.md)
- Ma trận độ phủ & quan hệ thứ bậc văn bản: [knowledge/coverage-matrix.md](knowledge/coverage-matrix.md)
- Sàn chất lượng bắt buộc: [CONSTRAINTS.md](CONSTRAINTS.md)

## 6. Đóng góp & Giấy phép

- Rất hoan nghênh mọi góp ý, bổ sung văn bản pháp luật công khai mới và cải tiến quy tắc Tấm khiên — vui lòng xem [CONTRIBUTING.md](CONTRIBUTING.md) và [SECURITY.md](SECURITY.md) trước khi mở Issue / Pull Request.
- Kho lưu trữ này được phát hành theo giấy phép **MIT** — xem chi tiết tại [LICENSE](LICENSE).
