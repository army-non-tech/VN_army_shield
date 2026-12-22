# Tầng 1 — Hạ tầng kỹ thuật (`technical_infrastructure`)

> **Phạm vi tầng:** An toàn hệ thống thông tin, phân vùng và cách ly mạng (mạng LAN độc lập / air-gap), bảo mật thiết bị đầu cuối, phần cứng, mật mã truyền dẫn, kiểm soát truy cập kỹ thuật và quản lý ứng dụng/dịch vụ Internet trong Bộ Quốc phòng.
>
> **Nguồn chuẩn hóa:** Trích yếu công khai phục vụ tra cứu ngoại tuyến từ [registry/documents.yaml](../../registry/documents.yaml), các tệp PDF trích xuất được văn bản trong `corpus/raw/` và tài liệu tham chiếu công khai đã kiểm chứng. Không chứa thông tin mật, dữ liệu đơn vị thật hay đường dẫn nội bộ máy cá nhân.

## 1. Bảng tổng hợp văn bản thuộc tầng

| `doc_id` | Số hiệu | Tên văn bản | Ban hành | Trạng thái | Liên tầng | Mức độ trích xuất nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| `vn-luat-116-2025` | `116/2025/QH15` | Luật An ninh mạng | 2025 *(hiệu lực 01/07/2026)* | `effective` | `security_regulations`, `data_governance` | PDF scan; đối chiếu từ trích yếu tham chiếu công khai |
| `vn-nd-331-2026` | `331/2026/NĐ-CP` | Nghị định về bảo vệ an ninh mạng đối với hệ thống thông tin | 2026-08-19 | `effective` | — | PDF scan (44 trang), **chưa trích xuất toàn văn** |
| `vn-nd-343-2026` | `343/2026/NĐ-CP` | Nghị định hướng dẫn Luật An ninh mạng và phân công bảo vệ an ninh mạng (BTL 86 / BQP) | 2026-09-03 *(hiệu lực 03/09/2026)* | `effective` | `security_regulations` | PDF scan; đối chiếu từ trích yếu tham chiếu công khai |
| `vn-tt-81-2025-bqp` | `81/2025/TT-BQP` | Thông tư quy định quản lý, cung cấp, sử dụng ứng dụng, dịch vụ và thông tin trên mạng Internet trong Bộ Quốc phòng | 2025 *(hiệu lực 15/09/2025)* | `effective` | `security_regulations` | PDF có text (`corpus/raw/TT81.2025BQP.pdf`, 11 trang) |

---

## 2. Yêu cầu cốt lõi chuẩn hóa (`KB-L1-xxx`)

### Nhóm A — Luật An ninh mạng (`vn-luat-116-2025`)

#### `KB-L1-001` — Khái niệm trọng yếu về an ninh dữ liệu, mã độc và nhật ký hệ thống
- **Nguồn dẫn chiếu:** `vn-luat-116-2025` (`116/2025/QH15`), Điều 2 (Khoản 3, 9, 10, 11).
- **Nội dung chuẩn hóa:**
  - *An ninh dữ liệu (Khoản 3):* Bảo đảm chất lượng dữ liệu và hoạt động xử lý, sử dụng dữ liệu trên không gian mạng tránh bị truy cập, sử dụng, tiết lộ, sửa đổi trái phép hoặc phá hoại.
  - *Phần mềm độc hại (Khoản 9):* Phần mềm gây hoạt động bất thường cho HTTT hoặc sao chép, sửa đổi, xóa trái phép thông tin lưu trữ.
  - *Phần cứng độc hại (Khoản 10):* Bộ phận vật lý thiết kế có chủ đích hoặc gắn thêm ngoài cấu thành chuẩn để thu thập trái phép hoặc phá hoại hệ thống.
  - *Nhật ký hệ thống (Khoản 11):* Tập hợp bản ghi phản ánh thời gian, người dùng, hoạt động, trạng thái của hệ thống phục vụ quản lý, giám sát và bảo mật.

#### `KB-L1-002` — Các hành vi bị nghiêm cấm liên quan hạ tầng, mã độc và công nghệ mới
- **Nguồn dẫn chiếu:** `vn-luat-116-2025` (`116/2025/QH15`), Điều 7 (Điểm c, g, h Khoản 2; Khoản 3–6) và Khoản 1 Điều 15.
- **Nội dung chuẩn hóa:**
  - Nghiêm cấm chiếm đoạt, mua bán, làm lộ thông tin bí mật; nghe lén, ghi âm, ghi hình trái phép; tiết lộ/kinh doanh sản phẩm mật mã dân sự không rõ nguồn gốc (Điểm c Khoản 2 Điều 7).
  - Nghiêm cấm dùng AI hoặc công nghệ mới để giả mạo video, hình ảnh, giọng nói trái pháp luật (Điểm g Khoản 2 Điều 7).
  - Nghiêm cấm thu thập, sử dụng, phát tán, kinh doanh trái pháp luật dữ liệu cá nhân (Điểm h Khoản 2 Điều 7).
  - Nghiêm cấm tấn công mạng, gián điệp mạng, phát tán mã độc, xâm nhập trái phép và vô hiệu hóa biện pháp bảo vệ an ninh mạng (Khoản 3–6 Điều 7; Điểm c Khoản 1 Điều 15).
  - Nghiêm cấm đưa thông tin bí mật nhà nước, bí mật công tác, bí mật cá nhân lên không gian mạng trái pháp luật (Điểm d Khoản 1 Điều 15).

#### `KB-L1-003` — Phân loại 5 cấp độ hệ thống thông tin (HTTT)
- **Nguồn dẫn chiếu:** `vn-luat-116-2025` (`116/2025/QH15`), Điều 8 và Điều 9.
- **Nội dung chuẩn hóa:**
  - *Cấp độ 1:* Tổn hại quyền, lợi ích hợp pháp của tổ chức, cá nhân.
  - *Cấp độ 2:* Tổn hại nghiêm trọng quyền, lợi ích hợp pháp hoặc tổn hại lợi ích công cộng.
  - *Cấp độ 3:* Tổn hại đặc biệt nghiêm trọng quyền, lợi ích hợp pháp; nghiêm trọng lợi ích công cộng; hoặc tổn hại đến an ninh quốc gia.
  - *Cấp độ 4:* Tổn hại đặc biệt nghiêm trọng lợi ích công cộng, trật tự an toàn xã hội hoặc nghiêm trọng đến an ninh quốc gia.
  - *Cấp độ 5:* HTTT quan trọng về an ninh quốc gia (Điều 9), gây tổn hại đặc biệt nghiêm trọng đến an ninh quốc gia nếu bị xâm phạm (bao gồm HTTT quân sự, an ninh, cơ yếu và HTTT xử lý BMNN).

#### `KB-L1-004` — Kiểm tra mã độc/phần cứng độc hại, mật mã cơ yếu và nguồn lực bảo vệ
- **Nguồn dẫn chiếu:** `vn-luat-116-2025` (`116/2025/QH15`), Khoản 4 Điều 11; Khoản 2 Điều 15; Điều 17; Điều 34; Điều 38.
- **Nội dung chuẩn hóa:**
  - Chủ quản HTTT phải kiểm tra an ninh mạng để phát hiện, loại bỏ mã độc, phần cứng độc hại, khắc phục lỗ hổng bảo mật (Khoản 2 Điều 15; Điều 17).
  - Nhân sự vận hành, bảo vệ HTTT cấp độ 3, 4, 5 phải được tập huấn kiến thức, kỹ năng chuyên sâu (Điều 34).
  - Dự án CNTT, chuyển đổi số của cơ quan nhà nước phải bố trí **tối thiểu 15%** tổng kinh phí dự án cho công tác bảo vệ an ninh mạng (Điều 38).

---

### Nhóm B — Bảo vệ an ninh mạng đối với HTTT (`vn-nd-331-2026`)

#### `KB-L1-005` — Phạm vi điều chỉnh về bảo vệ an ninh mạng đối với hệ thống thông tin
- **Nguồn dẫn chiếu:** `vn-nd-331-2026` (`331/2026/NĐ-CP`), toàn văn bản (phạm vi xác minh từ metadata đăng ký `registry/documents.yaml`).
- **Nội dung chuẩn hóa:**
  - Quy định chi tiết bảo vệ an ninh mạng đối với hệ thống thông tin theo Luật An ninh mạng `116/2025/QH15`.
  - *Lưu ý minh bạch nguồn:* Tệp `corpus/raw/331_2026_nd-cp_19082026-signed.signed.pdf` là bản PDF scan 44 trang chưa OCR/trích xuất text toàn văn. **Chưa ghi nhận chi tiết số điều/khoản cụ thể** cho đến khi đối chiếu trực tiếp văn bản sau OCR.

---

### Nhóm C — Hướng dẫn Luật ANM và phân công bảo vệ ANM trong BQP (`vn-nd-343-2026`)

#### `KB-L1-006` — Lực lượng chuyên trách và thẩm quyền xác định cấp độ HTTT quân sự
- **Nguồn dẫn chiếu:** `vn-nd-343-2026` (`343/2026/NĐ-CP`), Điều 5; Khoản 3 Điều 7.
- **Nội dung chuẩn hóa:**
  - Lực lượng chuyên trách bảo vệ ANM thuộc BQP gồm **Cục Bảo vệ an ninh Quân đội** và **Bộ Tư lệnh Tác chiến không gian mạng (Bộ Tư lệnh 86)** (Điều 5).
  - Thẩm quyền phê duyệt cấp độ HTTT quân sự (Khoản 3 Điều 7):
    - *Cấp độ 1, 2:* Chủ quản HTTT tự xây dựng, thẩm định, phê duyệt theo hướng dẫn.
    - *Cấp độ 3:* Bộ Tư lệnh 86 thẩm định (`07 ngày làm việc`), chủ quản phê duyệt.
    - *Cấp độ 4:* Bộ Tư lệnh 86 thẩm định (`10 ngày làm việc`), trình Bộ trưởng BQP phê duyệt.
    - *Cấp độ 5:* Bộ Tư lệnh 86 thẩm định (`15 ngày làm việc`), báo cáo Bộ trưởng BQP, trình Thủ tướng Chính phủ phê duyệt.

#### `KB-L1-007` — Chứng nhận đủ điều kiện ANM trước khi vận hành và kiểm tra định kỳ
- **Nguồn dẫn chiếu:** `vn-nd-343-2026` (`343/2026/NĐ-CP`), Điều 9–12 (Khoản 4 Điều 11); Điều 13–14; Điều 15.
- **Nội dung chuẩn hóa:**
  - HTTT quân sự chỉ được đưa vào vận hành, kết nối mạng khi được **chứng nhận đủ điều kiện an ninh mạng** (Khoản 4 Điều 11); Bộ Tư lệnh 86 chủ trì thẩm định thiết kế, kiểm thử, đánh giá lỗ hổng/xâm nhập (`10 ngày làm việc`).
  - Chủ quản HTTT phải tự giám sát, tự cảnh báo, thu thập và phân tích nhật ký hệ thống, lưu lượng mạng (Điều 13–14).
  - Bắt buộc kiểm tra ANM khi: đưa phương tiện điện tử/dịch vụ ANM vào sử dụng, thay đổi hiện trạng hệ thống, kiểm tra định kỳ và khi xảy ra sự cố (Khoản 2 Điều 15).

#### `KB-L1-008` — Mật mã cơ yếu, an ninh vòng đời dữ liệu và thời hạn xử lý khẩn cấp
- **Nguồn dẫn chiếu:** `vn-nd-343-2026` (`343/2026/NĐ-CP`), Khoản 5 Điều 4; Điều 18; Điều 21–22; Điều 25–26.
- **Nội dung chuẩn hóa:**
  - Dữ liệu, thông tin thuộc BMNN phải được bảo vệ bằng **mật mã cơ yếu** khi lưu trữ, truyền đưa trên không gian mạng (Điều 18).
  - Bảo đảm an ninh dữ liệu xuyên suốt toàn bộ vòng đời dữ liệu, tương ứng mức độ phân loại và cấp độ HTTT (Khoản 5 Điều 4; Điều 21–22).
  - Thời hạn xử lý yêu cầu: gỡ bỏ thông tin vi phạm trong **06 giờ** (khẩn cấp: **01 giờ**); cung cấp thông tin, dữ liệu kỹ thuật theo yêu cầu lực lượng chuyên trách trong **24 giờ** (khẩn cấp: **06 giờ**) (Điều 25–26).

---

### Nhóm D — Quản lý ứng dụng, dịch vụ và thông tin trên Internet trong BQP (`vn-tt-81-2025-bqp`)

#### `KB-L1-009` — Nguyên tắc quản lý và bảo đảm không lộ lọt bí mật trên Internet
- **Nguồn dẫn chiếu:** `vn-tt-81-2025-bqp` (`81/2025/TT-BQP`), Điều 3; Điều 4 (Khoản 1, 2, 3).
- **Nội dung chuẩn hóa:**
  - BQP thống nhất quản lý việc cung cấp, sử dụng ứng dụng, dịch vụ và thông tin trên Internet; phải gắn chặt với bảo vệ BMNN và bảo đảm ATTT, ANM (Điều 3 Khoản 1, 3).
  - Cổng TTĐT Bộ Quốc phòng (`https://mod.gov.vn` hoặc `https://bqp.vn`) là kênh cung cấp thông tin chính thống, tập trung; trang TTĐT của cơ quan, đơn vị phải là thành phần, sử dụng ít nhất 01 tên miền con và bảo đảm không lộ lọt bí mật (Điều 4; Điều 7 Khoản 4).

#### `KB-L1-010` — Trách nhiệm trên mạng xã hội và thời hạn gỡ bỏ 01 giờ
- **Nguồn dẫn chiếu:** `vn-tt-81-2025-bqp` (`81/2025/TT-BQP`), Điều 6 (Khoản 1, 2, 3).
- **Nội dung chuẩn hóa:**
  - Cá nhân dùng mạng xã hội cho mục đích cá nhân không được dùng thông tin liên quan đến cơ quan, đơn vị khi đăng ký tài khoản (Điểm a Khoản 1).
  - Không đăng tải, chia sẻ thông tin thuộc danh mục BMNN, thông tin vi phạm pháp luật hoặc chưa kiểm chứng (Điểm b Khoản 1).
  - Khi bị mất/chiếm quyền tài khoản hoặc phát hiện thông tin BMNN/bịa đặt, báo ngay cho lực lượng chuyên trách CNTT và bảo vệ an ninh Quân đội (Điểm c Khoản 1).
  - Ngăn chặn, gỡ bỏ thông tin vi phạm trên tài khoản của mình chậm nhất **01 giờ** kể từ khi có yêu cầu từ Bộ Tư lệnh 86, Cục Bảo vệ an ninh Quân đội hoặc cấp có thẩm quyền (Điểm d Khoản 1).

#### `KB-L1-011` — Quản lý ứng dụng, tên miền, Trung tâm dữ liệu BQP và cấp phép Internet
- **Nguồn dẫn chiếu:** `vn-tt-81-2025-bqp` (`81/2025/TT-BQP`), Điều 11; Điều 13; Điều 14; Điều 15.
- **Nội dung chuẩn hóa:**
  - Ứng dụng, dịch vụ Internet phục vụ nhiệm vụ quân sự, quốc phòng phải hoàn thiện biên bản nghiệm thu, ban hành quy chế vận hành, cập nhật hệ thống quản lý ứng dụng trước khi sử dụng và báo cáo hằng quý về Bộ Tư lệnh 86 (Điều 11 Khoản 3).
  - Đăng ký, thuê, mua tên miền phải gửi thông tin cơ bản (tên miền, IP, mục đích, nhà cung cấp, thời hạn, đầu mối quản lý) về Bộ Tư lệnh 86 và Cổng TTĐT BQP (Điều 13 Khoản 1).
  - Ứng dụng, dịch vụ, CSDL cấp Bộ/ngành trên Internet cài đặt tại Trung tâm dữ liệu BQP (hoàn thành chuyển đổi trong 02 năm từ khi Thông tư có hiệu lực); nếu đặt tại đơn vị phải được Thủ trưởng BQP cho phép (Điều 14 Khoản 1–3).
  - Đăng ký, cấp phép sử dụng dịch vụ Internet trong Quân đội phải kèm **Phương án bảo đảm ATTT, ANM** cho thiết bị; thời hạn thẩm định **10 ngày làm việc** (Điều 15 Khoản 2–3).

---

## 3. Ví dụ áp dụng (100% dữ liệu giả lập)

- **Tình huống giả lập:** Nhóm kỹ thuật của *Đơn vị Mẫu A* triển khai công cụ nội bộ `demo-inventory-offline` chạy trên máy tính không kết nối Internet để quản lý số lượng vật tư giả lập (`VT-001`, `VT-002`).
- **Đối chiếu nhanh Tầng 1:**
  1. Kiểm tra nguồn gốc phần mềm/thư viện cài đặt ngoại tuyến, lưu mã băm kiểm tra toàn vẹn (SBOM, SHA-256) nhằm phòng ngừa mã độc/phần cứng độc hại (`KB-L1-001`, `KB-L1-004`).
  2. Xác định rõ máy trạm chạy ngoại tuyến (không cắm USB/thiết bị thu phát chưa kiểm tra) và lập nhật ký truy cập cục bộ (`KB-L1-001`, `KB-L1-007`).
  3. Nếu cần nâng cấp thành dịch vụ có kết nối Internet cho mục đích hành chính công khai, phải hoàn thiện phương án ATTT/ANM, xin cấp phép theo quy trình `10 ngày làm việc` và gửi báo cáo quản lý ứng dụng/tên miền về đầu mối chuyên trách (`KB-L1-007`, `KB-L1-011`).
