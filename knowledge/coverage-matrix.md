# Ma trận độ phủ văn bản pháp luật (3 tầng bảo mật)

> Tài liệu được sinh tự động từ `registry/documents.yaml` phục vụ tra cứu ngoại tuyến (Offline-First).

## 1. Thống kê độ phủ theo 3 tầng

| Tầng | Mã tầng | Tổng (primary) | Hiệu lực (`effective`) | Chính (`canonical`) | Liên tầng (`cross_cutting`) | Đánh giá |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Hạ tầng kỹ thuật | `technical_infrastructure` | 4 | 4 | 4 | 3 | Đạt chuẩn |
| Quản trị dữ liệu | `data_governance` | 7 | 4 | 5 | 4 | Đạt chuẩn |
| Quy định an ninh | `security_regulations` | 7 | 5 | 5 | 6 | Đạt chuẩn |

## 2. Danh mục văn bản chuẩn (`canonical: true`)

| `doc_id` | Số hiệu | Tên văn bản | Tầng chính | Liên tầng | Trạng thái | Trích xuất text |
| --- | --- | --- | --- | --- | --- | --- |
| `vn-luat-116-2025` | `116/2025/QH15` | Luật An ninh mạng | `technical_infrastructure` | `security_regulations`, `data_governance` | `effective` | Scan |
| `vn-nd-331-2026` | `331/2026/NĐ-CP` | Nghị định về bảo vệ an ninh mạng đối với hệ thống thông tin | `technical_infrastructure` | — | `effective` | Scan |
| `vn-nd-343-2026` | `343/2026/NĐ-CP` | Nghị định hướng dẫn Luật An ninh mạng và phân công bảo vệ an ninh mạng (BTL 86 / BQP) | `technical_infrastructure` | `security_regulations` | `effective` | Scan |
| `vn-tt-81-2025-bqp` | `81/2025/TT-BQP` | Thông tư quy định quản lý, cung cấp, sử dụng ứng dụng, dịch vụ và thông tin trên mạng Internet trong Bộ Quốc phòng | `technical_infrastructure` | `security_regulations` | `effective` | Có |
| `vn-luat-60-2024` | `60/2024/QH15` | Luật Dữ liệu | `data_governance` | — | `amended` | Có |
| `vn-luat-91-2025` | `91/2025/QH15` | Luật Bảo vệ dữ liệu cá nhân | `data_governance` | `security_regulations` | `effective` | Scan |
| `vn-nd-356-2025` | `356/2025/NĐ-CP` | Nghị định quy định chi tiết một số điều của Luật Bảo vệ dữ liệu cá nhân | `data_governance` | — | `effective` | Scan |
| `vn-tt-230-2026-bqp` | `230/2026/TT-BQP` | Thông tư quy định bảo vệ dữ liệu cá nhân trong Bộ Quốc phòng | `data_governance` | `security_regulations` | `effective` | Scan |
| `vn-tt-185-2026-bqp` | `185/2026/TT-BQP` | Thông tư hướng dẫn triển khai hoạt động thử nghiệm có kiểm soát sử dụng dữ liệu thuộc lĩnh vực quốc phòng | `data_governance` | `technical_infrastructure` | `effective` | Có |
| `vn-luat-117-2025` | `117/2025/QH15` | Luật Bảo vệ bí mật nhà nước | `security_regulations` | `data_governance` | `effective` | Scan |
| `vn-nd-63-2026` | `63/2026/NĐ-CP` | Nghị định quy định chi tiết một số điều và biện pháp thi hành Luật Bảo vệ bí mật nhà nước | `security_regulations` | `technical_infrastructure` | `effective` | Scan |
| `vn-tt-115-2026-bqp` | `115/2026/TT-BQP` | Thông tư quy định về công tác bảo vệ bí mật nhà nước trong Bộ Quốc phòng | `security_regulations` | — | `effective` | Có |
| `vn-nd-330-2026` | `330/2026/NĐ-CP` | Nghị định quy định xử phạt vi phạm hành chính trong lĩnh vực an ninh mạng và bảo vệ dữ liệu cá nhân | `security_regulations` | `data_governance`, `technical_infrastructure` | `effective` | Scan |
| `vn-qd-2165-2026` | `2165/QĐ-TTg` | Quyết định ban hành Danh mục bí mật nhà nước lĩnh vực tài chính | `security_regulations` | `data_governance` | `effective` | Scan |

## 3. Văn bản tạm hoãn / ngoài bộ chuẩn (`canonical: false`)

| `doc_id` | Số hiệu | Tên văn bản | Tầng chính | Trạng thái |
| --- | --- | --- | --- | --- |
| `vn-qd-1308-2026` | `1308/QĐ-TTg` | Quyết định phê duyệt Chiến lược dữ liệu quốc gia giai đoạn 2026 - 2030, tầm nhìn đến năm 2045 | `data_governance` | `deferred` |
| `vn-pdf-qd476ttg` | `476/QĐ-TTg` | Quyết định ban hành Danh mục bí mật nhà nước thuộc lĩnh vực công nghiệp và thương mại | `security_regulations` | `deferred` |
| `vn-pdf-tt181-2026bqp` | `181/2026/TT-BQP` | Thông tư quy định quản lý nhiệm vụ khoa học, công nghệ và đổi mới sáng tạo trong Bộ Quốc phòng | `security_regulations` | `deferred` |
| `vn-pdf-tt194-2026bqp` | `194/2026/TT-BQP` | Thông tư quy định quản lý hoạt động thông tin khoa học quân sự trong Bộ Quốc phòng | `data_governance` | `deferred` |

## 4. Quan hệ thứ bậc giữa các văn bản

| Văn bản nguồn | Quan hệ | Văn bản đích | Ghi chú |
| --- | --- | --- | --- |
| `vn-luat-116-2025` (116/2025/QH15) | `amends` | `vn-luat-60-2024` (60/2024/QH15) | Sửa đổi, bổ sung một số điều của Luật Dữ liệu số 60/2024/QH15. |
| `vn-nd-331-2026` (331/2026/NĐ-CP) | `details` | `vn-luat-116-2025` (116/2025/QH15) | Quy định chi tiết bảo vệ an ninh mạng đối với hệ thống thông tin theo Luật An ninh mạng 116/2025/QH15. |
| `vn-nd-343-2026` (343/2026/NĐ-CP) | `guides` | `vn-luat-116-2025` (116/2025/QH15) | Hướng dẫn thi hành Luật An ninh mạng 116/2025/QH15 và phân công trách nhiệm bảo vệ ANM (BTL 86 / BQP). |
| `vn-nd-356-2025` (356/2025/NĐ-CP) | `details` | `vn-luat-91-2025` (91/2025/QH15) | Quy định chi tiết một số điều của Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15. |
| `vn-tt-230-2026-bqp` (230/2026/TT-BQP) | `details` | `vn-luat-91-2025` (91/2025/QH15) | Quy định chi tiết bảo vệ dữ liệu cá nhân trong phạm vi Bộ Quốc phòng. |
| `vn-tt-230-2026-bqp` (230/2026/TT-BQP) | `details` | `vn-nd-356-2025` (356/2025/NĐ-CP) | Cụ thể hóa Nghị định 356/2025/NĐ-CP trong lĩnh vực quốc phòng. |
| `vn-tt-185-2026-bqp` (185/2026/TT-BQP) | `guides` | `vn-luat-60-2024` (60/2024/QH15) | Hướng dẫn thử nghiệm có kiểm soát sử dụng dữ liệu theo Luật Dữ liệu 60/2024/QH15 (đã sửa đổi bởi Luật 116/2025/QH15). |
| `vn-tt-185-2026-bqp` (185/2026/TT-BQP) | `guides` | `vn-luat-91-2025` (91/2025/QH15) | Tuân thủ quy định bảo vệ dữ liệu cá nhân khi thử nghiệm dữ liệu lĩnh vực quốc phòng. |
| `vn-nd-63-2026` (63/2026/NĐ-CP) | `details` | `vn-luat-117-2025` (117/2025/QH15) | Quy định chi tiết một số điều và biện pháp thi hành Luật Bảo vệ bí mật nhà nước 117/2025/QH15. |
| `vn-tt-115-2026-bqp` (115/2026/TT-BQP) | `details` | `vn-luat-117-2025` (117/2025/QH15) | Quy định chi tiết công tác bảo vệ bí mật nhà nước trong Bộ Quốc phòng theo Luật 117/2025/QH15 và Nghị định 63/2026/NĐ-CP. |
| `vn-nd-330-2026` (330/2026/NĐ-CP) | `guides` | `vn-luat-116-2025` (116/2025/QH15) | Chế tài xử phạt vi phạm hành chính liên quan đến thi hành Luật An ninh mạng 116/2025/QH15. |
| `vn-nd-330-2026` (330/2026/NĐ-CP) | `guides` | `vn-luat-91-2025` (91/2025/QH15) | Chế tài xử phạt vi phạm hành chính trong lĩnh vực bảo vệ dữ liệu cá nhân theo Luật 91/2025/QH15. |
| `vn-qd-2165-2026` (2165/QĐ-TTg) | `details` | `vn-luat-117-2025` (117/2025/QH15) | Ban hành danh mục bí mật nhà nước lĩnh vực tài chính căn cứ Luật Bảo vệ bí mật nhà nước 117/2025/QH15. |

## 5. Cảnh báo và khoảng trống

- Có 10 văn bản chuẩn là bản PDF scan (`text_extractable: false`) cần OCR khi trích dẫn nguyên văn chi tiết.
