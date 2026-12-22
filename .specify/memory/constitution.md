<!--
Sync Impact Report:
- Version change: Template (unversioned) → 1.0.0 (Initial ratification)
- Modified principles: Initialized 5 core principles from template slots:
  - [PRINCIPLE_1_NAME] → I. Ưu tiên Tuyệt đối Tài liệu Công khai & Không Chứa Thông tin Mật (NON-NEGOTIABLE)
  - [PRINCIPLE_2_NAME] → II. Bao phủ Đủ Ba Tầng Bảo mật Quân sự
  - [PRINCIPLE_3_NAME] → III. Tuyển chọn Không Chồng chéo & Nguồn Chuẩn Duy nhất
  - [PRINCIPLE_4_NAME] → IV. Thiết kế Ngoại tuyến Trước tiên (Offline-First) & Kiểm soát Cục bộ
  - [PRINCIPLE_5_NAME] → V. Truy xuất Nguồn gốc, Tối giản & Khả năng Kiểm chứng
- Added sections:
  - Phạm vi Tài liệu & Ràng buộc Bảo mật
  - Quy trình Tuyển chọn & Cổng Kiểm soát Chất lượng
  - Governance
- Removed sections: None
- Follow-up TODOs: None
-->

# Military Defense Security Constitution

## Core Principles

### I. Ưu tiên Tuyệt đối Tài liệu Công khai & Không Chứa Thông tin Mật (NON-NEGOTIABLE)

Kho lưu trữ CHỈ ĐƯỢC PHÉP (MUST) lưu trữ, tổng hợp và trích dẫn các văn bản quy phạm pháp luật, tiêu chuẩn kỹ thuật và tài liệu hướng dẫn đã được ban hành **công khai chính thức** (công báo, cổng thông tin điện tử cơ quan nhà nước, chuẩn mở quốc tế). TUYỆT ĐỐI KHÔNG (MUST NOT) đưa vào kho lưu trữ bất kỳ tài liệu nào có dấu độ mật (Tuyệt mật, Tối mật, Mật), văn bản lưu hành nội bộ không công khai, sơ đồ hạ tầng thật, cấu hình thiết bị thật, số liệu tài chính/quân số hoặc định danh đơn vị cụ thể. Mọi kịch bản minh họa, cấu hình tham chiếu và dữ liệu kiểm thử PHẢI (MUST) sử dụng dữ liệu giả lập (mock/synthetic data).

*Lý do*: Đảm bảo tuân thủ nghiêm ngặt quy định pháp luật về bảo vệ bí mật nhà nước, an ninh mạng và chuẩn mực ISO/IEC 15408, đồng thời giữ an toàn tuyệt đối khi kho lưu trữ được sao chép, cộng tác hoặc kiểm toán.

### II. Bao phủ Đủ Ba Tầng Bảo mật Quân sự

Danh mục văn bản và tài liệu kỹ thuật trong kho PHẢI (MUST) bao phủ đầy đủ và cân đối ba tầng cốt lõi của bảo mật quốc phòng:

1. **Hạ tầng kỹ thuật (Technical Infrastructure)**: An toàn hệ thống thông tin, phân vùng và cách ly mạng (air-gap/network segmentation), bảo mật thiết bị đầu cuối, phần cứng, mật mã truyền dẫn và kiểm soát truy cập kỹ thuật.
2. **Quản trị dữ liệu (Data Governance)**: Phân loại dữ liệu, bảo vệ dữ liệu cá nhân, kiểm soát vòng đời dữ liệu, lưu trữ cục bộ, sao lưu/phục hồi, truy vết nhật ký và chống thất thoát dữ liệu (DLP).
3. **Quy định an ninh (Security Regulations & Compliance)**: Hành lang pháp lý, quy chế quản lý an toàn thông tin, tiêu chuẩn đánh giá tuân thủ, quy trình ứng cứu sự cố, trách nhiệm pháp lý và kiểm tra an ninh.

Mọi tài liệu được nạp vào kho PHẢI (MUST) được gán nhãn rõ ràng vào một tầng chính (primary layer) và tối đa các tầng liên quan (cross-cutting tags) nếu văn bản có tính liên tầng.

*Lý do*: Ngăn ngừa khoảng trống phòng thủ giữa lớp kỹ thuật, lớp dữ liệu và lớp pháp lý — ba trụ cột không thể tách rời trong hệ thống bảo mật quân sự.

### III. Tuyển chọn Không Chồng chéo & Nguồn Chuẩn Duy nhất

Việc lựa chọn văn bản PHẢI (MUST) tuân thủ nguyên tắc tối giản hóa sự trùng lặp: không lưu đồng thời nhiều văn bản cùng điều chỉnh một nội dung ở cùng cấp độ hiệu lực. Việc giữ nhiều văn bản liên quan CHỈ được phép khi chúng tạo thành chuỗi thứ bậc pháp lý rõ ràng (ví dụ: Luật → Nghị định hướng dẫn → Thông tư quy định chi tiết) và mỗi văn bản bổ sung giá trị quy định riêng biệt. Mỗi văn bản PHẢI (MUST) có hồ sơ siêu dữ liệu chuẩn gồm: mã định danh, số hiệu, cơ quan ban hành, ngày ban hành, nguồn công khai xác thực, tầng áp dụng và trạng thái hiệu lực (`effective`, `amended`, `superseded`). Khi có văn bản mới thay thế hoặc sửa đổi, kho PHẢI (MUST) cập nhật ngay văn bản chuẩn ưu tiên (canonical source).

*Lý do*: Tránh mâu thuẫn khi tra cứu, giảm nhiễu tri thức và đảm bảo mọi đối chiếu tuân thủ luôn bám vào quy định mới nhất còn hiệu lực.

### IV. Thiết kế Ngoại tuyến Trước tiên (Offline-First) & Kiểm soát Cục bộ

Toàn bộ cấu trúc kho lưu trữ, chỉ mục tra cứu, siêu dữ liệu (Markdown/YAML/JSON/SQLite) và các công cụ tự động hóa (nếu có) PHẢI (MUST) hoạt động hoàn toàn cục bộ mà không phụ thuộc vào kết nối Internet, API đám mây hay dịch vụ ngoài. Mã nguồn công cụ PHẢI (MUST) không hardcode đường dẫn máy cục bộ, khóa bí mật hoặc thông tin môi trường, đồng thời PHẢI (MUST) thực hiện kiểm tra hợp lệ đầu vào (input validation) cho mọi tệp và tham số đầu vào.

*Lý do*: Đáp ứng đặc thù vận hành trong môi trường mạng cách ly (air-gapped) của lĩnh vực quân sự, đảm bảo khả năng đóng gói, kiểm soát và di chuyển trọn vẹn sang máy ngoại tuyến.

### V. Truy xuất Nguồn gốc, Tối giản & Khả năng Kiểm chứng

Mọi tóm tắt, ma trận tuân thủ, danh mục kiểm tra (checklist) hoặc khuyến nghị kỹ thuật xây dựng trong kho PHẢI (MUST) trích dẫn chính xác đến số hiệu văn bản, điều, khoản và điểm của tài liệu công khai gốc. Cấu trúc thư mục, định dạng dữ liệu và công cụ hỗ trợ PHẢI (MUST) giữ ở mức tối giản vừa đủ cho mục tiêu sử dụng (YAGNI), dễ kiểm chứng tự động (kiểm tra schema siêu dữ liệu, phát hiện trùng lặp, kiểm tra liên kết và quét từ khóa nhạy cảm).

*Lý do*: Đảm bảo độ tin cậy pháp lý và kỹ thuật cho mọi nội dung tổng hợp, đồng thời giữ kho lưu trữ gọn nhẹ, bền vững và dễ bảo trì lâu dài.

## Phạm vi Tài liệu & Ràng buộc Bảo mật

- **Tiêu chí tiếp nhận (Inclusion Criteria)**: Văn bản quy phạm pháp luật (Luật, Nghị định, Quyết định, Thông tư) và tiêu chuẩn kỹ thuật công khai có liên quan trực tiếp đến ít nhất một trong ba tầng: Hạ tầng kỹ thuật, Quản trị dữ liệu, Quy định an ninh.
- **Tiêu chí loại trừ (Exclusion Criteria)**: Tài liệu mật ở mọi cấp độ; văn bản lưu hành nội bộ chưa được công bố công khai; văn bản đã hết hiệu lực hoàn toàn (trừ trường hợp lưu trữ lịch sử có gắn nhãn `superseded` rõ ràng để phục vụ đối chiếu chuyển tiếp); tài liệu trùng phạm vi điều chỉnh không mang lại quy định mới.
- **Kiểm soát định danh & Dữ liệu nhạy cảm**: Trước mọi thao tác ghi nhận hoặc chia sẻ, nội dung văn bản tổng hợp, tệp cấu hình và mã nguồn PHẢI (MUST) được rà soát để đảm bảo không chứa thông tin định danh cá nhân (PII) thật, tên đơn vị cụ thể, địa chỉ IP/tên miền nội bộ hoặc khóa xác thực.
- **Tính toàn vẹn nguồn**: Các tệp văn bản gốc công khai (như PDF đã ký số/ban hành chính thức) PHẢI (MUST) được bảo toàn nguyên vẹn (read-only/immutable reference); mọi phân tích, trích yếu và phân tầng PHẢI (MUST) lưu ở các tệp dẫn xuất tách biệt (Markdown/JSON/YAML).

## Quy trình Tuyển chọn & Cổng Kiểm soát Chất lượng

Mọi đề xuất bổ sung, sửa đổi văn bản hoặc tính năng mới trong kho PHẢI (MUST) đi qua 4 cổng kiểm soát theo thứ tự:

1. **Cổng 1 — Xác minh Tính Công khai & An toàn Dữ liệu**: Kiểm tra nguồn ban hành công khai, xác nhận không có dấu mật, không chứa thông tin nội bộ hoặc dữ liệu thật của đơn vị.
2. **Cổng 2 — Kiểm tra Phân tầng & Chống Chồng chéo**: Xác định tầng áp dụng (Hạ tầng kỹ thuật / Quản trị dữ liệu / Quy định an ninh), đối chiếu với danh mục hiện có để xác nhận không trùng phạm vi hoặc đã khai báo đúng quan hệ thứ bậc/thay thế.
3. **Cổng 3 — Chuẩn hóa Siêu dữ liệu & Truy xuất Nguồn gốc**: Điền đủ siêu dữ liệu bắt buộc, kiểm tra liên kết trích dẫn đến điều/khoản gốc và đảm bảo không phụ thuộc tài nguyên trực tuyến.
4. **Cổng 4 — Rà soát Tuân thủ Hiến pháp**: Đối chiếu thay đổi với toàn bộ 5 nguyên tắc cốt lõi trước khi thực hiện commit hoặc hợp nhất nhánh.

## Governance

Hiến pháp này có hiệu lực cao nhất đối với mọi đặc tả (spec), kế hoạch triển khai (plan), quy trình tuyển chọn văn bản và mã nguồn trong kho lưu trữ `Military Defense Security`. Mọi thực hành hoặc quy ước khác mâu thuẫn với Hiến pháp đều không có hiệu lực.

- **Quy trình sửa đổi (Amendment Procedure)**: Mọi đề xuất sửa đổi Hiến pháp PHẢI (MUST) nêu rõ lý do thay đổi, phạm vi ảnh hưởng tới cấu trúc kho hoặc danh mục văn bản hiện hữu, kèm phương án chuyển đổi (migration plan) nếu làm thay đổi nguyên tắc phân tầng hoặc tiêu chí loại trừ, và PHẢI (MUST) được người chủ trì dự án phê duyệt trước khi áp dụng.
- **Chính sách phiên bản (Versioning Policy)**: Áp dụng Semantic Versioning (`MAJOR.MINOR.PATCH`):
  - `MAJOR`: Xóa bỏ, thay đổi căn bản hoặc thu hẹp nguyên tắc quản trị không tương thích ngược.
  - `MINOR`: Bổ sung nguyên tắc mới, thêm tầng kiến trúc hoặc mở rộng đáng kể quy định/cổng kiểm soát.
  - `PATCH`: Làm rõ câu chữ, sửa lỗi chính tả hoặc tinh chỉnh nhỏ không thay đổi ngữ nghĩa quản trị.
- **Rà soát tuân thủ (Compliance Review)**: Mỗi lần bổ sung đợt văn bản mới, tạo đặc tả tính năng (`/speckit-specify`) hoặc thiết kế kế hoạch (`/speckit-plan`) PHẢI (MUST) thực hiện đối chiếu tuân thủ Hiến pháp, đặc biệt là Cổng 1 (Công khai & Không chứa thông tin mật) và Cổng 2 (Đủ 3 tầng & Không chồng chéo).

**Version**: 1.0.0 | **Ratified**: 2026-12-22 | **Last Amended**: 2026-12-22
