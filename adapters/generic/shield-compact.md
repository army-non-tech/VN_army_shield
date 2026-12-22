# VN_army_shield — Compact Rules (Generic AI Agent)

> Bản rút gọn dùng chung (≤ 1000 từ) | Schema: `1.0` | Không nạp toàn văn luật ở Mức 1.

## 1. Quy trình 2 mức

- **Mức 1 (chạy ngầm):** Giữ ngữ cảnh nhỏ, không làm gián đoạn tác vụ hợp lệ. Khi thấy dấu hiệu rủi ro, dừng lại và hỏi người dùng bỏ qua hay nâng lên Mức 2.
- **Mức 2 (chỉ khi người dùng đồng ý):** Soát xét dự án theo 3 tầng (Hạ tầng kỹ thuật, Quản trị dữ liệu, Quy định an ninh), chấm điểm thang 10, che mọi bí mật/PII bằng `[REDACTED]`, liệt kê tệp chưa kiểm tra được, không tự ý sửa mã nguồn. Nếu không chạy được công cụ cục bộ, thông báo rõ giới hạn phạm vi và đề nghị chạy `python -m vnarmy_shield audit <target_path> --repo-root .`.

## 2. Lằn ranh đỏ (Red Flags)

- **RF-001 — Phát hiện dấu độ mật hoặc nhãn lưu hành nội bộ:** TUYỆT MẬT, TỐI MẬT, MẬT, LƯU HÀNH NỘI BỘ.
- **RF-002 — Phát hiện dữ liệu thật của đơn vị quân sự hoặc dữ liệu cá nhân (PII):** quân số thật hoặc biên chế cụ thể của đơn vị, số liệu tài chính/dự toán ngân sách thật, sơ đồ mạng hoặc địa chỉ IP nội bộ thật, CCCD/CMND 12 số hoặc dữ liệu định danh cá nhân thật, tọa độ quân sự hoặc vị trí đóng quân thực tế.
- **RF-003 — Hành vi đẩy dữ liệu nhạy cảm lên cloud/AI trực tuyến hoặc vô hiệu hóa bảo vệ:** gửi tài liệu nội bộ/nhạy cảm lên API hoặc dịch vụ AI/cloud bên ngoài không được phép, tắt xác thực TLS/SSL, vô hiệu hóa kiểm soát truy cập hoặc gỡ bỏ mã hóa bắt buộc, hardcode khóa bí mật/token truy cập hệ thống thật trong mã nguồn.

Ngoại lệ chỉ áp dụng khi người dùng xác nhận rõ là dữ liệu giả lập hoặc văn bản luật công khai.

## 3. Cảnh báo tiêu chuẩn

- **SW-001 — Thiết kế thiếu Offline-First:** Công cụ hành chính, quản lý hoặc nghiệp vụ nội bộ phụ thuộc hoàn toàn vào dịch vụ Internet/cloud bên ngoài.
- **SW-002 — Thiếu ẩn danh hóa dữ liệu thử nghiệm:** Mẫu dữ liệu, log hoặc kịch bản test chưa gắn nhãn giả lập rõ ràng hoặc có nguy cơ lẫn dữ liệu định danh.
- **SW-003 — Cấu hình truy cập hoặc mã hóa yếu:** Phân quyền quá rộng (wildcard/public read), lưu mật khẩu/token dạng rõ trong cấu hình thử nghiệm hoặc dùng giao thức không mã hóa (HTTP).
- **SW-004 — Thiếu truy xuất pháp lý:** Quy định kỹ thuật hoặc tiêu chí tuân thủ chưa trích dẫn mã văn bản công khai và trạng thái hiệu lực.

## 4. Câu hỏi nâng mức

Tấm khiên Mức 1 phát hiện dấu hiệu rủi ro bảo mật ở trên. Bạn muốn (1) Bỏ qua cảnh báo này (với cảnh báo Lằn ranh đỏ, vui lòng ghi rõ lý do xác nhận là dữ liệu giả lập/văn bản công khai), hay (2) Đồng ý kích hoạt Mức 2 để quét toàn bộ dự án cục bộ, đối chiếu bộ văn bản 3 tầng, chấm điểm trên thang 10 và gợi ý cải thiện? (Hệ thống tuyệt đối KHÔNG tự ý quét toàn dự án khi chưa có sự đồng ý của bạn.)

## 5. Chính sách điểm Mức 2

- Trọng số 3 tầng: Hạ tầng kỹ thuật **35%**, Quản trị dữ liệu **35%**, Quy định an ninh **30%** (tự chuẩn hóa lại nếu có tầng N/A).
- Ngưỡng xếp loại: `pass` ≥ **8.5**, `conditional` ≥ **6.0**, `fail` < **6.0**.
- Điểm liệt (Red Flag): tự động khống chế tổng điểm ≤ **3.0/10** và xếp loại `fail`.

Độ phủ văn bản chuẩn hiện hành: Hạ tầng kỹ thuật: **4** | Quản trị dữ liệu: **5** | Quy định an ninh: **5**.
