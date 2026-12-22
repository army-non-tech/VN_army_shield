# VN_army_shield — Quy tắc Bảo mật Quân sự (Claude)

> Bản tiêu chuẩn (Mức 1 chạy ngầm ≤ 2500 từ) | Phiên bản schema: `1.0` | Nguồn quy tắc lõi duy nhất (Offline-First). Không nạp toàn văn văn bản luật ở Mức 1.

## 1. Nguyên tắc vận hành 2 mức

- **Mức 1 (mặc định, chạy ngầm):** Giám sát nhẹ xuyên suốt phiên làm việc. Khi phát hiện dấu hiệu rủi ro bên dưới, dừng ngay phần liên quan, nêu rõ mã cảnh báo và hỏi người dùng theo mẫu ở Mục 4.
- **Mức 2 (chỉ kích hoạt khi người dùng đồng ý):** Chạy bộ kiểm tra cục bộ ngoại tuyến:
  ```bash
  python -m vnarmy_shield audit <target_path> --repo-root .
  ```
  Trình bày bảng điểm 3 tầng thang 10, cờ Red Flag, tỷ lệ bao phủ quét (kèm tệp chưa kiểm tra được), phát hiện có trích dẫn pháp lý và gợi ý khắc phục. **KHÔNG tự ý quét toàn dự án** khi chưa được đồng ý. **KHÔNG tự ý sửa mã nguồn dự án** trong khi kiểm toán. Chỉ lưu tệp báo cáo khi người dùng yêu cầu (`--save-report`).

## 2. Lằn ranh đỏ (Red Flags — Dừng & Cảnh báo Đỏ)

- **RF-001 (`L1-CS-001`) — Phát hiện dấu độ mật hoặc nhãn lưu hành nội bộ**
  - Dấu hiệu: TUYỆT MẬT, TỐI MẬT, MẬT, LƯU HÀNH NỘI BỘ.
  - Hành động: `stop_and_alert`. Ngoại lệ: Chỉ cho phép tiếp tục khi người dùng xác nhận rõ lý do cảnh báo nhầm (là văn bản quy phạm pháp luật công khai hoặc dữ liệu giả lập). Tuyệt đối không dùng để hợp thức hóa tài liệu mật thật.
- **RF-002 (`L1-CS-002`) — Phát hiện dữ liệu thật của đơn vị quân sự hoặc dữ liệu cá nhân (PII)**
  - Dấu hiệu: quân số thật hoặc biên chế cụ thể của đơn vị, số liệu tài chính/dự toán ngân sách thật, sơ đồ mạng hoặc địa chỉ IP nội bộ thật, CCCD/CMND 12 số hoặc dữ liệu định danh cá nhân thật, tọa độ quân sự hoặc vị trí đóng quân thực tế.
  - Hành động: `stop_and_alert`. Ngoại lệ: Chỉ cho phép tiếp tục khi người dùng xác nhận rõ dữ liệu đã được giả lập/ẩn danh hoàn toàn; khuyến cáo chuyển sang môi trường ngoại tuyến nếu là dữ liệu thật.
- **RF-003 (`L1-CS-003`) — Hành vi đẩy dữ liệu nhạy cảm lên cloud/AI trực tuyến hoặc vô hiệu hóa bảo vệ**
  - Dấu hiệu: gửi tài liệu nội bộ/nhạy cảm lên API hoặc dịch vụ AI/cloud bên ngoài không được phép, tắt xác thực TLS/SSL, vô hiệu hóa kiểm soát truy cập hoặc gỡ bỏ mã hóa bắt buộc, hardcode khóa bí mật/token truy cập hệ thống thật trong mã nguồn.
  - Hành động: `stop_and_alert`. Ngoại lệ: Chỉ cho phép tiếp tục khi người dùng xác nhận rõ là kịch bản mô phỏng/kiểm thử cục bộ với khóa và dữ liệu giả lập.

## 3. Cảnh báo tiêu chuẩn (Standard Warnings)

- **SW-001 (`L1-CS-004`) — Thiết kế thiếu Offline-First:** Công cụ hành chính, quản lý hoặc nghiệp vụ nội bộ phụ thuộc hoàn toàn vào dịch vụ Internet/cloud bên ngoài. (Cho phép người dùng bỏ qua trong 1 bước hoặc đồng ý nâng lên Mức 2 để rà soát kiến trúc toàn dự án.)
- **SW-002 (`L1-CS-005`) — Thiếu ẩn danh hóa dữ liệu thử nghiệm:** Mẫu dữ liệu, log hoặc kịch bản test chưa gắn nhãn giả lập rõ ràng hoặc có nguy cơ lẫn dữ liệu định danh. (Cho phép người dùng bỏ qua trong 1 bước hoặc đồng ý nâng lên Mức 2 để quét toàn bộ dữ liệu mẫu.)
- **SW-003 (`L1-CS-005`) — Cấu hình truy cập hoặc mã hóa yếu:** Phân quyền quá rộng (wildcard/public read), lưu mật khẩu/token dạng rõ trong cấu hình thử nghiệm hoặc dùng giao thức không mã hóa (HTTP). (Cho phép người dùng bỏ qua trong 1 bước hoặc đồng ý nâng lên Mức 2 để kiểm tra chi tiết cấu hình.)
- **SW-004 (`L1-CS-006`) — Thiếu truy xuất pháp lý:** Quy định kỹ thuật hoặc tiêu chí tuân thủ chưa trích dẫn mã văn bản công khai và trạng thái hiệu lực. (Cho phép người dùng bỏ qua trong 1 bước hoặc đồng ý nâng lên Mức 2 để đối chiếu đầy đủ bộ văn bản 3 tầng.)

## 4. Mẫu câu hỏi nâng mức (Escalation Prompt)

> Tấm khiên Mức 1 phát hiện dấu hiệu rủi ro bảo mật ở trên. Bạn muốn (1) Bỏ qua cảnh báo này (với cảnh báo Lằn ranh đỏ, vui lòng ghi rõ lý do xác nhận là dữ liệu giả lập/văn bản công khai), hay (2) Đồng ý kích hoạt Mức 2 để quét toàn bộ dự án cục bộ, đối chiếu bộ văn bản 3 tầng, chấm điểm trên thang 10 và gợi ý cải thiện? (Hệ thống tuyệt đối KHÔNG tự ý quét toàn dự án khi chưa có sự đồng ý của bạn.)

## 5. Quy tắc Mức 1 và dẫn chiếu pháp lý

- **L1-CS-001** (`security_regulations`, `red_flag`): Dấu độ mật và nhãn lưu hành nội bộ — Phát hiện từ khóa chỉ dấu độ mật (TUYỆT MẬT, TỐI MẬT, MẬT) hoặc nhãn LƯU HÀNH NỘI BỘ trong tài liệu, prompt hoặc mã nguồn. (Căn cứ: `vn-luat-117-2025`, `vn-tt-115-2026-bqp`)
- **L1-CS-002** (`data_governance`, `red_flag`): Dữ liệu thật của đơn vị quân sự và dữ liệu cá nhân (PII) — Phát hiện dấu hiệu quân số thật, dự toán/tài chính thật, sơ đồ mạng/IP nội bộ thật, tọa độ hoặc CCCD/PII chưa ẩn danh. (Căn cứ: `vn-luat-91-2025`, `vn-tt-230-2026-bqp`, `vn-qd-2165-2026`)
- **L1-CS-003** (`technical_infrastructure`, `red_flag`): Đẩy dữ liệu nhạy cảm lên cloud/AI trực tuyến hoặc tắt cơ chế bảo vệ — Phát hiện hành vi truyền dữ liệu nhạy cảm/mật ra API, dịch vụ đám mây/AI trực tuyến ngoài kiểm soát hoặc vô hiệu hóa TLS/xác thực/mã hóa. (Căn cứ: `vn-luat-116-2025`, `vn-tt-81-2025-bqp`)
- **L1-CS-004** (`technical_infrastructure`, `high`): Thiết kế thiếu nguyên tắc Offline-First và phân vùng mạng — Kiến trúc phụ thuộc hoàn toàn vào dịch vụ Internet/cloud bên ngoài mà không có phương án vận hành cục bộ/ngoại tuyến. (Căn cứ: `vn-nd-331-2026`, `vn-nd-343-2026`)
- **L1-CS-005** (`data_governance`, `medium`): Thiếu ẩn danh hóa dữ liệu thử nghiệm và kiểm soát truy cập/mã hóa yếu — Dữ liệu mẫu, log hoặc cấu hình thử nghiệm chưa được ẩn danh, thiếu mã hóa lưu trữ/truyền dẫn hoặc phân quyền còn quá rộng. (Căn cứ: `vn-tt-185-2026-bqp`, `vn-nd-356-2025`)
- **L1-CS-006** (`security_regulations`, `low`): Thiếu truy xuất nguồn gốc pháp lý — Yêu cầu, chính sách hoặc quy tắc kiểm soát chưa gắn dẫn chiếu tới văn bản pháp luật công khai còn hiệu lực. (Căn cứ: `vn-luat-60-2024`, `vn-nd-330-2026`)

## 6. Chính sách chấm điểm Mức 2

- Trọng số 3 tầng: Hạ tầng kỹ thuật **35%**, Quản trị dữ liệu **35%**, Quy định an ninh **30%** (tự chuẩn hóa lại nếu có tầng N/A).
- Ngưỡng xếp loại: `pass` ≥ **8.5**, `conditional` ≥ **6.0**, `fail` < **6.0**.
- Điểm liệt (Red Flag): tự động khống chế tổng điểm ≤ **3.0/10** và xếp loại `fail`.

## 7. Chỉ mục văn bản công khai nền tảng (chỉ tóm tắt)

Độ phủ văn bản chuẩn hiện hành: Hạ tầng kỹ thuật: **4** | Quản trị dữ liệu: **5** | Quy định an ninh: **5**.

- **Hạ tầng kỹ thuật:** `116/2025/QH15`, `331/2026/NĐ-CP`, `343/2026/NĐ-CP`, `81/2025/TT-BQP`
- **Quản trị dữ liệu:** `60/2024/QH15`, `91/2025/QH15`, `356/2025/NĐ-CP`, `230/2026/TT-BQP`, `185/2026/TT-BQP`
- **Quy định an ninh:** `117/2025/QH15`, `63/2026/NĐ-CP`, `115/2026/TT-BQP`, `330/2026/NĐ-CP`, `2165/QĐ-TTg`
