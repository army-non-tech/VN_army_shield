# Chính sách Bảo mật (`SECURITY.md`)

## 1. Ranh giới An toàn Dữ liệu của `VN_army_shield`

- `VN_army_shield` là kho tri thức **100% tài liệu công khai** và công cụ kiểm tra **Offline-First** (chạy hoàn toàn cục bộ, không truyền dữ liệu dự án ra ngoài).
- Kho **KHÔNG** lưu trữ, thu thập hay tiếp nhận tài liệu bí mật nhà nước, văn bản lưu hành nội bộ, thông tin đơn vị quân sự cụ thể hoặc dữ liệu cá nhân thật.

## 2. Báo cáo Lỗ hổng hoặc Rò rỉ Thông tin Nhạy cảm

Nếu bạn phát hiện:
1. Lỗ hổng bảo mật trong công cụ `vnarmy_shield` (như path traversal, bỏ sót redaction trong báo cáo, regex gây treo ReDoS); hoặc
2. Một Issue / Pull Request / tệp vô tình chứa thông tin nhạy cảm, dấu độ mật hoặc văn bản chưa được công bố công khai;

Vui lòng:
- **KHÔNG** trích dẫn lại nội dung nhạy cảm đó trong bình luận công khai.
- Báo cáo riêng tư thông qua tính năng **GitHub Security Advisories** (*Security → Report a vulnerability*) của kho lưu trữ `VN_army_shield` để người quản trị xử lý và gỡ bỏ khỏi lịch sử Git ngay lập tức.

## 3. Khuyến cáo khi sử dụng Tấm khiên với AI Agent trực tuyến

Khi sử dụng các gói adapter Mức 1 trên các AI Agent kết nối Internet, tuyệt đối không tải lên tài liệu mật hoặc dữ liệu thật. Luôn chuyển sang dữ liệu giả lập hoặc chạy bộ kiểm tra cục bộ Mức 2 (`python -m vnarmy_shield audit <path>`) trong môi trường ngoại tuyến.
