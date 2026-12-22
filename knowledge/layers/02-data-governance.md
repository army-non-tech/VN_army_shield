# Tầng 2 — Quản trị dữ liệu (`data_governance`)

> **Phạm vi tầng:** Phân loại dữ liệu, bảo vệ dữ liệu cá nhân (cơ bản, nhạy cảm và đặc thù quân sự/quốc phòng), kiểm soát vòng đời dữ liệu, khử nhận dạng, lưu trữ cục bộ, sao lưu/xóa hủy an toàn, truy vết nhật ký, kiểm soát AI/dữ liệu lớn/sinh trắc học và thử nghiệm có kiểm soát dữ liệu quốc phòng.
>
> **Nguồn chuẩn hóa:** Trích yếu công khai phục vụ tra cứu ngoại tuyến từ [registry/documents.yaml](../../registry/documents.yaml), các tệp PDF trích xuất được văn bản trong `corpus/raw/` và tài liệu tham chiếu công khai đã kiểm chứng. Không chứa dữ liệu cá nhân thật, thông tin đơn vị thật hay đường dẫn máy cá nhân.

## 1. Bảng tổng hợp văn bản thuộc tầng

| `doc_id` | Số hiệu | Tên văn bản | Ban hành | Trạng thái | Liên tầng | Mức độ trích xuất nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| `vn-luat-60-2024` | `60/2024/QH15` | Luật Dữ liệu | 2024-11-30 *(hiệu lực 01/07/2025)* | `amended` *(sửa đổi một phần bởi `vn-luat-116-2025`)* | — | PDF có text (`corpus/raw/luat60.pdf`, 23 trang) |
| `vn-luat-91-2025` | `91/2025/QH15` | Luật Bảo vệ dữ liệu cá nhân | 2025 *(hiệu lực 01/01/2026)* | `effective` | `security_regulations` | PDF scan; đối chiếu từ trích yếu tham chiếu công khai |
| `vn-nd-356-2025` | `356/2025/NĐ-CP` | Nghị định quy định chi tiết một số điều của Luật Bảo vệ dữ liệu cá nhân | 2025 *(ban hành 31/12/2025, hiệu lực 01/01/2026)* | `effective` | — | PDF scan; đối chiếu từ trích yếu tham chiếu công khai |
| `vn-tt-230-2026-bqp` | `230/2026/TT-BQP` | Thông tư quy định bảo vệ dữ liệu cá nhân trong Bộ Quốc phòng | 2026 *(ban hành 16/12/2026, hiệu lực 01/02/2027)* | `effective` | `security_regulations` | PDF scan; đối chiếu từ trích yếu tham chiếu công khai |
| `vn-tt-185-2026-bqp` | `185/2026/TT-BQP` | Thông tư hướng dẫn triển khai hoạt động thử nghiệm có kiểm soát sử dụng dữ liệu thuộc lĩnh vực quốc phòng | 2026-11-07 *(hiệu lực 29/12/2026)* | `effective` | `technical_infrastructure` | PDF có text (`corpus/raw/TT185.2026BQP.pdf`, 18 trang) |

---

## 2. Yêu cầu cốt lõi chuẩn hóa (`KB-L2-xxx`)

### Nhóm A — Luật Dữ liệu (`vn-luat-60-2024`)

#### `KB-L2-001` — Phân loại dữ liệu theo tính chất chia sẻ và mức độ quan trọng
- **Nguồn dẫn chiếu:** `vn-luat-60-2024` (`60/2024/QH15`), Điều 3 (Khoản 1–7) và Điều 13 (Khoản 1–3).
- **Nội dung chuẩn hóa:**
  - *Theo tính chất chia sẻ:* dữ liệu dùng chung, dữ liệu dùng riêng, dữ liệu mở (Điểm a Khoản 1 Điều 13).
  - *Theo mức độ quan trọng:* **dữ liệu cốt lõi** (tác động trực tiếp đến quốc phòng, an ninh, đối ngoại, kinh tế vĩ mô...), **dữ liệu quan trọng** (có thể tác động đến các lĩnh vực trên) và dữ liệu khác (Điểm b Khoản 1 Điều 13; Khoản 6–7 Điều 3).
  - Bộ Quốc phòng thực hiện quản lý nhà nước về dữ liệu và dữ liệu cơ yếu thuộc phạm vi quản lý (Điểm c Khoản 2 Điều 8).

#### `KB-L2-002` — Hành vi bị nghiêm cấm, bảo đảm chất lượng và lưu trữ dữ liệu
- **Nguồn dẫn chiếu:** `vn-luat-60-2024` (`60/2024/QH15`), Điều 10; Điều 12; Điều 14 (Khoản 1, 3, 4); Điều 16.
- **Nội dung chuẩn hóa:**
  - Nghiêm cấm lợi dụng xử lý/quản trị dữ liệu xâm phạm lợi ích quốc gia, quốc phòng, an ninh; cấm tấn công, chiếm đoạt, phá hoại CSDL; cấm giả mạo, làm sai lệch, làm mất, làm hư hỏng dữ liệu (Điều 10 Khoản 1–3).
  - Bảo đảm dữ liệu chính xác, hợp lệ, toàn vẹn, đầy đủ, cập nhật kịp thời, thống nhất (Điều 12 Khoản 1).
  - Dữ liệu dùng riêng và dữ liệu lĩnh vực quốc phòng, an ninh, đối ngoại, cơ yếu chỉ lưu trữ tại Trung tâm dữ liệu quốc gia khi có sự đồng ý của chủ sở hữu dữ liệu (Điều 14 Khoản 4).
  - Cơ quan nhà nước phải cung cấp công cụ và **phân quyền truy cập, truy xuất** dữ liệu để bảo đảm an ninh, an toàn (Điều 16 Khoản 2).

#### `KB-L2-003` — Mã hóa, chuyển dữ liệu xuyên biên giới và quản lý rủi ro dữ liệu
- **Nguồn dẫn chiếu:** `vn-luat-60-2024` (`60/2024/QH15`), Điều 22 (Khoản 1–3); Điều 23 (Khoản 2–3); Điều 25 (Khoản 1, 4); Điều 27 (Khoản 1–3).
- **Nội dung chuẩn hóa:**
  - Dữ liệu thuộc danh mục BMNN **phải được mã hóa bằng mật mã cơ yếu** khi lưu trữ, truyền, nhận, chia sẻ trên mạng máy tính (Điều 22 Khoản 1).
  - Chuyển, xử lý dữ liệu cốt lõi, dữ liệu quan trọng xuyên biên giới (gồm chuyển tới hệ thống lưu trữ nước ngoài, chuyển cho tổ chức/cá nhân nước ngoài, hoặc xử lý trên nền tảng nước ngoài) phải bảo đảm quốc phòng, an ninh và quyền lợi hợp pháp theo pháp luật Việt Nam (Điều 23 Khoản 2–3).
  - Chủ quản dữ liệu cốt lõi, dữ liệu quan trọng phải định kỳ đánh giá rủi ro (quyền riêng tư, an ninh mạng, nhận dạng/truy cập) và thông báo cho đơn vị chuyên trách thuộc Bộ Công an, Bộ Quốc phòng (Điều 25 Khoản 1, 4).
  - Biện pháp bảo vệ dữ liệu phải áp dụng xuyên suốt vòng đời xử lý: chính sách, quản lý, kỹ thuật và nhân lực (Điều 27 Khoản 1).

---

### Nhóm B — Luật Bảo vệ dữ liệu cá nhân (`vn-luat-91-2025`)

#### `KB-L2-004` — Khái niệm dữ liệu cá nhân, khử nhận dạng và hành vi bị nghiêm cấm
- **Nguồn dẫn chiếu:** `vn-luat-91-2025` (`91/2025/QH15`), Điều 2 (Khoản 1, 11); Điều 7; Điều 9.
- **Nội dung chuẩn hóa:**
  - *Dữ liệu cá nhân (DLCN)* gồm DLCN cơ bản và DLCN nhạy cảm; dữ liệu sau khi **khử nhận dạng** (xóa bỏ/thay thế định danh để không thể xác định cá nhân cụ thể) không còn là DLCN (Điều 2 Khoản 1, 11).
  - Nghiêm cấm xử lý DLCN nhằm chống Nhà nước, ảnh hưởng quốc phòng/an ninh; cản trở bảo vệ DLCN; mua bán DLCN (trừ luật định); chiếm đoạt, cố ý làm lộ, làm mất DLCN (Điều 7).
  - Sự đồng ý của chủ thể dữ liệu phải rõ ràng, cụ thể, có thể kiểm chứng (Điều 9); các trường hợp không cần đồng ý theo Điều 19.

#### `KB-L2-005` — Xóa/hủy an toàn, chống tái nhận dạng, DPIA và báo cáo vi phạm dân sự
- **Nguồn dẫn chiếu:** `vn-luat-91-2025` (`91/2025/QH15`), Điều 14 (Khoản 3, 6); Điều 20–23.
- **Nội dung chuẩn hóa:**
  - Phải kiểm soát việc xóa, hủy DLCN ngăn chặn khôi phục trái phép (Khoản 3 Điều 14) và ngăn chặn tái nhận dạng trái phép sau khử nhận dạng (Khoản 6 Điều 14).
  - Phải tuân thủ điều kiện chuyển DLCN xuyên biên giới (Điều 20) và lập hồ sơ đánh giá tác động xử lý DLCN (DPIA — Điều 21–22).
  - *Khu vực dân sự:* Thông báo vi phạm DLCN cho cơ quan chuyên trách thuộc Bộ Công an chậm nhất **72 giờ** kể từ khi phát hiện (Điều 23).

#### `KB-L2-006` — AI, dữ liệu sinh trắc học và ghi âm/ghi hình nơi công cộng
- **Nguồn dẫn chiếu:** `vn-luat-91-2025` (`91/2025/QH15`), Điều 30; Điều 31; Điều 32.
- **Nội dung chuẩn hóa:**
  - Xử lý DLCN bằng AI, dữ liệu lớn, chuỗi khối, điện toán đám mây phải đúng mục đích, giới hạn cần thiết và phân loại mức độ rủi ro (Điều 30).
  - Dữ liệu sinh trắc học (khuôn mặt, vân tay, mống mắt, giọng nói...) và dữ liệu vị trí là DLCN nhạy cảm: phải bảo vệ vật lý chặt chẽ, hạn chế tối đa quyền truy cập, giám sát chống xâm nhập và **mã hóa mạnh** (Điều 31).
  - Ghi âm, ghi hình nơi công cộng không cần đồng ý trong trường hợp bảo vệ ANQG/TTATXH hoặc theo luật định, nhưng **phải thông báo** cho chủ thể biết và chỉ lưu trữ trong thời gian cần thiết (Điều 32).

---

### Nhóm C — Chi tiết Luật Bảo vệ dữ liệu cá nhân (`vn-nd-356-2025`)

#### `KB-L2-007` — Phân loại DLCN cơ bản vs nhạy cảm và yêu cầu hạn chế truy cập
- **Nguồn dẫn chiếu:** `vn-nd-356-2025` (`356/2025/NĐ-CP`), Điều 3; Điều 4 (Khoản 1, 2); Điều 6 (Khoản 3, 4).
- **Nội dung chuẩn hóa:**
  - *DLCN cơ bản (Điều 3):* 11 nhóm (họ tên, ngày sinh, giới tính, địa chỉ, quốc tịch, **hình ảnh cá nhân**, SĐT/số định danh/biển số xe, hôn nhân, gia đình, tài khoản số, thông tin định danh khác không thuộc Điều 4).
  - *DLCN nhạy cảm (Điều 4):* dân tộc/chủng tộc, chính trị/tôn giáo, đời sống riêng tư, sức khỏe, **sinh trắc học/di truyền**, đời sống tình dục, dữ liệu tội phạm, **vị trí định vị**, thông tin đăng nhập/ảnh CCCD, tài khoản tài chính/ngân hàng, dữ liệu theo dõi hành vi mạng.
  - Xử lý DLCN nhạy cảm bắt buộc có quy định phân quyền giới hạn truy cập, quy trình xử lý và biện pháp bảo mật (Khoản 2 Điều 4).
  - Cấm thiết lập phương thức **mặc định đồng ý** (Khoản 3 Điều 6).

#### `KB-L2-008` — Biện pháp kỹ thuật cho Dữ liệu lớn, AI, Blockchain, Đám mây và sự cố sinh trắc học
- **Nguồn dẫn chiếu:** `vn-nd-356-2025` (`356/2025/NĐ-CP`), Điều 9; Điều 10 (Khoản 2, 3, 5, 6); Điều 11; Điều 12 (Khoản 4); Điều 17–19; Điều 28–29.
- **Nội dung chuẩn hóa:**
  - *Dữ liệu lớn (Điều 9):* Bắt buộc xác thực đa yếu tố (MFA) phù hợp mức nhạy cảm, mã hóa/ẩn danh khi truyền và kiểm tra lỗ hổng định kỳ.
  - *Hệ thống AI (Điều 10):* Kết quả suy luận giúp xác định cá nhân vẫn là DLCN (Khoản 2); phải thông báo, giải thích thuật toán và cho phép từ chối (Khoản 3); thực hiện 5 nhóm biện pháp bảo đảm an toàn, giám sát, cảnh báo sớm và **đánh giá tuân thủ 01 năm/lần** (Khoản 5); cho phép chỉnh sửa, ẩn danh, xóa hồ sơ nhận dạng (Khoản 6).
  - *Chuỗi khối (Điều 11):* Không lưu trực tiếp DLCN trên chuỗi khối; chỉ lưu dạng khử nhận dạng hoặc giá trị băm.
  - *Điện toán đám mây (Điều 12 Khoản 4):* Mã hóa DLCN ở cả trạng thái nghỉ và trạng thái truyền; đánh giá tuân thủ `01 năm/lần`.
  - *Sự cố sinh trắc học/vị trí (Điều 29):* Thông báo cho chủ thể bị ảnh hưởng trong **72 giờ** và lưu hồ sơ vi phạm tối thiểu **05 năm** kể từ khi khắc phục xong.

---

### Nhóm D — Bảo vệ dữ liệu cá nhân trong Bộ Quốc phòng (`vn-tt-230-2026-bqp`)

#### `KB-L2-009` — Dữ liệu cá nhân đặc thù quân sự, quốc phòng và nguyên tắc bảo vệ
- **Nguồn dẫn chiếu:** `vn-tt-230-2026-bqp` (`230/2026/TT-BQP`), Khoản 4 Điều 3; Điều 4; Điều 11.
- **Nội dung chuẩn hóa:**
  - *DLCN đặc thù quân sự, quốc phòng, cơ yếu (Khoản 4 Điều 3):* Gồm DLCN thuộc phạm vi BMNN; số hiệu quân nhân, chức vụ, quân hàm, vị trí công tác; dữ liệu chính trị, sức khỏe, đơn vị công tác, khen thưởng/kỷ luật; **dữ liệu ghi âm, ghi hình tại công trình quốc phòng, khu quân sự**; và DLCN phục vụ trực tiếp nhiệm vụ chỉ huy, huấn luyện, sẵn sàng chiến đấu, cơ yếu.
  - Phải gắn bảo vệ DLCN với bảo vệ BMNN và an ninh mạng; áp dụng **mã hóa, phân quyền, kiểm soát truy cập, ghi nhật ký** (Điều 4).
  - Nghiêm cấm chuyển DLCN đặc thù quân sự, quốc phòng, cơ yếu xuyên biên giới khi chưa được phê duyệt/thẩm định (Điều 11).

#### `KB-L2-010` — Xóa/hủy không thể khôi phục, nhật ký, ghi hình khu quân sự và báo cáo 48 giờ
- **Nguồn dẫn chiếu:** `vn-tt-230-2026-bqp` (`230/2026/TT-BQP`), Khoản 3–4 Điều 8; Điều 9; Khoản 1 Điều 12; Khoản 3 Điều 14; Khoản 3 Điều 16; Khoản 5 Điều 25; Khoản 2 Điều 27.
- **Nội dung chuẩn hóa:**
  - Xóa, hủy DLCN phải ngăn chặn khôi phục trái phép (Khoản 3 Điều 8) và ngăn chặn tái nhận dạng trái phép sau khử nhận dạng (Khoản 4 Điều 8).
  - Ghi âm, ghi hình tại khu quân sự/công trình quốc phòng phải có thông báo (trừ nhiệm vụ mật/đặc thù) và được quản lý như DLCN đặc thù quân sự (Điều 9).
  - **AI trong BQP (Khoản 3 Điều 14):** Chỉ được dùng DLCN thuộc phạm vi quản lý của BQP để huấn luyện, phát triển, kiểm thử, vận hành AI khi có **quyết định của người đứng đầu hoặc cấp có thẩm quyền**.
  - **Nhật ký hệ thống (Khoản 3 Điều 16; Khoản 2 Điều 27):** Bắt buộc ghi lại, lưu trữ nhật ký truy cập và hoạt động xử lý DLCN; Bộ Tư lệnh 86 thẩm định điều kiện bảo vệ DLCN trên HTTT quân sự (Khoản 5 Điều 25).
  - **Thời hạn báo cáo vi phạm trong BQP (Khoản 1 Điều 12):** Chậm nhất **48 giờ** kể từ khi phát hiện, báo cáo bằng văn bản (Mẫu số 01) cho **Bộ Tư lệnh 86** và **Cục Bảo vệ an ninh Quân đội/Tổng cục Chính trị** *(khác với mốc 72 giờ khu vực dân sự)*.

---

### Nhóm E — Thử nghiệm có kiểm soát dữ liệu lĩnh vực quốc phòng (`vn-tt-185-2026-bqp`)

#### `KB-L2-011` — Phạm vi áp dụng và loại trừ đối với sandbox dữ liệu quốc phòng
- **Nguồn dẫn chiếu:** `vn-tt-185-2026-bqp` (`185/2026/TT-BQP`), Điều 1 (Khoản 1, 2); Điều 3; Điều 4.
- **Nội dung chuẩn hóa:**
  - Hướng dẫn cấp, điều chỉnh, gia hạn, thu hồi Giấy chứng nhận tham gia/kết thúc hoạt động thử nghiệm có kiểm soát (sandbox) sử dụng dữ liệu thuộc lĩnh vực quốc phòng theo Nghị định `169/2025/NĐ-CP`.
  - **Loại trừ (Khoản 2 Điều 1):** Không áp dụng cho thử nghiệm dữ liệu thuộc **danh mục BMNN, dữ liệu quan trọng, dữ liệu cốt lõi** thuộc lĩnh vực quốc phòng; và hoạt động thử nghiệm triển khai trong phạm vi nội bộ của cơ quan, đơn vị thuộc BQP.
  - Mọi hoạt động thử nghiệm phải tuân thủ bảo vệ BMNN, bảo vệ DLCN, an ninh mạng, an ninh dữ liệu (Điều 4 Khoản 2).

#### `KB-L2-012` — Thời hạn thử nghiệm, giám sát, báo cáo và căn cứ thu hồi
- **Nguồn dẫn chiếu:** `vn-tt-185-2026-bqp` (`185/2026/TT-BQP`), Điều 6; Điều 8; Điều 9 (Khoản 1–3); Điều 11; Điều 15; Điều 19 (Khoản 3).
- **Nội dung chuẩn hóa:**
  - Lấy ý kiến Bộ Tư lệnh 86 và Cục Bảo vệ an ninh Quân đội trước khi trình Bộ trưởng BQP cấp Giấy chứng nhận tham gia (Điều 6 Khoản 2).
  - Thời gian thử nghiệm tối đa **02 năm**, gia hạn **01 lần** không quá thời gian đã phê duyệt; đề nghị gia hạn gửi trước tối thiểu **30 ngày** (Điều 8 Khoản 1).
  - Báo cáo định kỳ **hàng quý** (hoặc đột xuất ngay khi có sự cố) theo mẫu `HĐTN04`; kiểm tra tại chỗ định kỳ **01 lần/năm**; thời hạn khắc phục tồn tại là **30 ngày** (Điều 11 Khoản 2–4).
  - Thu hồi Giấy chứng nhận nếu vi phạm bảo vệ BMNN, bảo vệ DLCN, không triển khai sau 45 ngày, hoặc phát sinh sự cố không khắc phục được (Điều 9 Khoản 1).
  - Chuyển tiếp: đơn vị đã được phép thử nghiệm trước ngày hiệu lực (`29/12/2026`) phải nộp hồ sơ cấp Giấy chứng nhận trong **30 ngày** (Điều 19 Khoản 3).

---

## 3. Ví dụ áp dụng (100% dữ liệu giả lập)

- **Tình huống giả lập:** Ứng dụng quản lý tăng gia nội bộ dùng bảng SQLite cục bộ lưu dữ liệu giả lập `{"ma_mau": "NV-001", "ho_ten": "Nguyễn Văn Mẫu", "anh_dai_dien": null, "nhom_san_luong": "A"}`.
- **Đối chiếu nhanh Tầng 2:**
  1. Nhận diện `ho_ten` thuộc DLCN cơ bản (`KB-L2-007`); nếu thay thế bằng mã giả danh `NV-001` và tách bảng ánh xạ bảo vệ riêng thì giảm thiểu rủi ro nhận dạng (`KB-L2-004`). Không đưa ảnh khuôn mặt hoặc tọa độ sinh trắc học nếu không bắt buộc (`KB-L2-006`).
  2. Khi xóa bản ghi cũ trên SQLite cục bộ, áp dụng xóa an toàn (ví dụ `PRAGMA secure_delete = ON`, `VACUUM`, `wal_checkpoint(TRUNCATE)`) để ngăn chặn khôi phục trái phép (`KB-L2-005`, `KB-L2-010`).
  3. Không đồng bộ tệp dữ liệu lên dịch vụ đám mây công cộng nước ngoài (`KB-L2-003`, `KB-L2-009`). Nếu phát hiện lộ/mất dữ liệu mẫu thuộc phạm vi quản lý đặc thù, áp dụng quy trình báo cáo trong **48 giờ** theo TT 230 (`KB-L2-010`).
