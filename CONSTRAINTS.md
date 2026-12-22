# CONSTRAINTS — Khóa Sàn Chất Lượng Dự Án (`VN_army_shield`)

Tài liệu này khóa cứng các ngưỡng chất lượng và an toàn tối thiểu cho kho lưu trữ `VN_army_shield`. Mọi đóng góp, nhánh triển khai và bản phát hành PHẢI tuân thủ tuyệt đối.

## 1. Bảo mật & An toàn Dữ liệu (NON-NEGOTIABLE)
- **Cấm tài liệu mật / nội bộ:** TUYỆT ĐỐI KHÔNG đưa tài liệu mang dấu độ mật (`Tuyệt mật`, `Tối mật`, `Mật`), văn bản lưu hành nội bộ không công khai, PII thật, tên đơn vị cụ thể, địa chỉ IP/tên miền nội bộ hoặc khóa bí mật vào kho lưu trữ.
- **Dữ liệu giả lập:** Mọi fixture, ví dụ cấu hình và test case PHẢI sử dụng dữ liệu giả lập (mock/synthetic data).
- **Chống rò rỉ thứ cấp:** Báo cáo thẩm định Mức 2 PHẢI che/lược bỏ giá trị dữ liệu nhạy cảm theo `redaction_patterns` và chỉ ghi tệp cục bộ khi người dùng đồng ý rõ ràng.
- **Offline-First:** Toàn bộ công cụ trong `vnarmy_shield` PHẢI chạy ngoại tuyến hoàn toàn, không gọi API đám mây và không hardcode đường dẫn máy cá nhân.

## 2. Kiểm thử & Khóa Sàn Chất Lượng (`z-test`)
- **Cấm xóa test:** Không được xóa, vô hiệu hóa hoặc thêm `skip`/`xfail` vô lý vào bài kiểm thử hiện có để né lỗi.
- **Cấm hạ chuẩn:** Không được nới lỏng các JSON Schema trong `registry/schemas/`, không tắt quy tắc điểm liệt (`Red Flag`), không nâng ngưỡng bỏ qua cảnh báo hoặc tự ý hạ ngưỡng điểm đạt trong `rules/scoring-policy.yaml`.
- **Cổng kiểm chứng bắt buộc:** Trước khi commit hoặc hợp nhất nhánh, PHẢI chạy và đạt **100% pass**:
  1. `pytest`
  2. `vnarmy-shield validate` (kiểm tra schema siêu dữ liệu, quy tắc, chính sách chấm điểm và cổng an toàn).

## 3. Tính Toàn vẹn Nguồn & Truy xuất Nguồn gốc
- Các tệp PDF công khai gốc trong `corpus/raw/` và `corpus/excluded/` là tham chiếu **chỉ đọc (immutable)** và được kiểm chứng bằng mã `sha256`.
- Mọi quy tắc kiểm tra trong `rules/audit-checks.yaml` PHẢI gắn dẫn chiếu rõ ràng (`doc_id`, `article`, `clause`, `note`) về văn bản công khai gốc.

## 4. Quy trình Thay đổi `CONSTRAINTS.md`
- Mọi đề xuất nới lỏng hoặc sửa đổi ràng buộc trong tệp này PHẢI nêu rõ lý do, phạm vi ảnh hưởng và được người chủ trì dự án phê duyệt trước khi áp dụng.
