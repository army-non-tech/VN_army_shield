# Tầng 3 — Quy định an ninh (`security_regulations`)

> **Phạm vi tầng:** Hành lang pháp lý về bảo vệ bí mật nhà nước (BMNN), phân loại độ mật, thời hạn bảo vệ, quy trình soạn thảo/sao chụp/tiêu hủy/chuyển giao tài liệu BMNN, kiểm soát thiết bị giữa môi trường mạng và môi trường mật, danh mục BMNN lĩnh vực tài chính và chế tài xử phạt vi phạm hành chính trong lĩnh vực ANM & bảo vệ DLCN.
>
> **Nguồn chuẩn hóa:** Trích yếu công khai phục vụ tra cứu ngoại tuyến từ [registry/documents.yaml](../../registry/documents.yaml), các tệp PDF trích xuất được văn bản trong `corpus/raw/` và tài liệu tham chiếu công khai đã kiểm chứng. Không chứa nội dung bí mật nhà nước, số liệu tài chính thật hay đường dẫn nội bộ máy cá nhân.

## 1. Bảng tổng hợp văn bản thuộc tầng

| `doc_id` | Số hiệu | Tên văn bản | Ban hành | Trạng thái | Liên tầng | Mức độ trích xuất nguồn |
| --- | --- | --- | --- | --- | --- | --- |
| `vn-luat-117-2025` | `117/2025/QH15` | Luật Bảo vệ bí mật nhà nước | 2025-12-10 *(hiệu lực 01/03/2026)* | `effective` | `data_governance` | PDF scan; đối chiếu từ trích yếu tham chiếu công khai *(có ngoại lệ từ khóa công khai)* |
| `vn-nd-63-2026` | `63/2026/NĐ-CP` | Nghị định quy định chi tiết một số điều và biện pháp thi hành Luật Bảo vệ bí mật nhà nước | 2026-02-28 | `effective` | `technical_infrastructure` | PDF scan (15 trang), **chưa trích xuất toàn văn** *(có dẫn chiếu gián tiếp qua `vn-tt-115-2026-bqp`)* |
| `vn-tt-115-2026-bqp` | `115/2026/TT-BQP` | Thông tư quy định về công tác bảo vệ bí mật nhà nước trong Bộ Quốc phòng | 2026-06-06 *(hiệu lực 01/10/2026)* | `effective` | — | PDF có text (`corpus/raw/TT115.2026BQP.pdf`, 40 trang) |
| `vn-nd-330-2026` | `330/2026/NĐ-CP` | Nghị định quy định xử phạt vi phạm hành chính trong lĩnh vực an ninh mạng và bảo vệ dữ liệu cá nhân | 2026-08-19 | `effective` | `data_governance`, `technical_infrastructure` | PDF scan (104 trang, 45.6 MB), **chưa trích xuất toàn văn** |
| `vn-qd-2165-2026` | `2165/QĐ-TTg` | Quyết định ban hành Danh mục bí mật nhà nước lĩnh vực tài chính | 2026-11-10 | `effective` | `data_governance` | PDF scan (5 trang), **chưa trích xuất toàn văn** *(có ngoại lệ từ khóa công khai)* |

---

## 2. Yêu cầu cốt lõi chuẩn hóa (`KB-L3-xxx`)

### Nhóm A — Luật Bảo vệ bí mật nhà nước (`vn-luat-117-2025`)

#### `KB-L3-001` — Khái niệm BMNN, lộ/mất BMNN và mạng LAN độc lập
- **Nguồn dẫn chiếu:** `vn-luat-117-2025` (`117/2025/QH15`), Điều 2 (Khoản 1, 3, 4, 5, 6).
- **Nội dung chuẩn hóa:**
  - *Bí mật nhà nước (Khoản 1):* Thông tin quan trọng do người có thẩm quyền xác định, chưa công khai, nếu bị lộ/mất có thể gây nguy hại đến lợi ích quốc gia, dân tộc.
  - *Lộ BMNN (Khoản 3):* Người không có trách nhiệm biết được BMNN; *Mất BMNN (Khoản 4):* Tài liệu, vật chứa BMNN không còn thuộc sự quản lý của người có trách nhiệm.
  - *Mạng LAN độc lập (Khoản 5):* Mạng cục bộ giới hạn trong trụ sở cơ quan, **không kết nối** với Internet, mạng viễn thông, mạng máy tính khác bên ngoài và có biện pháp phòng chống tấn công, thu thập trái phép.
  - *Văn bản điện tử BMNN (Khoản 6):* Văn bản chứa BMNN dưới dạng dữ liệu số.

#### `KB-L3-002` — Các hành vi bị nghiêm cấm tuyệt đối về bảo vệ BMNN
- **Nguồn dẫn chiếu:** `vn-luat-117-2025` (`117/2025/QH15`), Điều 5 (Khoản 1–10).
- **Nội dung chuẩn hóa:**
  - **Khoản 2:** Cấm soạn thảo, lưu giữ tài liệu BMNN trên máy tính/thiết bị kết nối mạng máy tính (trừ mạng LAN độc lập), Internet, viễn thông (trừ theo pháp luật cơ yếu).
  - **Khoản 3–5:** Cấm làm lộ, chiếm đoạt, mua bán, làm mất/hư hỏng BMNN; cấm thu thập, trao đổi, sao chụp, vận chuyển, tiêu hủy trái phép; cấm mang ra khỏi nơi lưu giữ trái phép.
  - **Khoản 7:** Cấm truyền đưa BMNN trên mạng máy tính (trừ mạng LAN độc lập), Internet, viễn thông trái pháp luật cơ yếu.
  - **Khoản 8:** Cấm dùng máy tính, thiết bị chưa bảo đảm an ninh, an toàn để soạn thảo, lưu giữ BMNN.
  - **Khoản 9:** Cấm dùng thiết bị thu/phát tín hiệu, ghi âm, ghi hình tại cuộc họp có nội dung BMNN khi chưa được phép.
  - **Khoản 10:** Cấm dùng **trí tuệ nhân tạo (AI)** hoặc công nghệ mới xâm phạm BMNN; cấm đăng tải, phát tán BMNN trên báo chí, Internet, mạng viễn thông.

#### `KB-L3-003` — Phạm vi BMNN cần rà soát trong công việc và dự án kỹ thuật
- **Nguồn dẫn chiếu:** `vn-luat-117-2025` (`117/2025/QH15`), Điều 7 (Khoản 2, 5, 7, 8, 11).
- **Nội dung chuẩn hóa:**
  - *Quốc phòng, an ninh, cơ yếu (Khoản 2):* Chiến lược/kế hoạch phòng thủ; tổ chức và hoạt động lực lượng vũ trang (phiên hiệu, biên chế, quân số); công trình quốc phòng, vũ khí, khí tài, hậu cần trọng yếu; sản phẩm và mạng liên lạc cơ yếu.
  - *Kinh tế / ngân sách QP (Khoản 5):* Hàng dự trữ quốc gia, đấu thầu phục vụ ANQG; số liệu ngân sách nhà nước về quốc phòng, an ninh.
  - *Khoa học và công nghệ (Khoản 7):* Sáng chế, nhiệm vụ KHCN phục vụ quốc phòng, an ninh; HTTT quan trọng về ANQG và mạng dùng riêng.
  - *Đào tạo & tổ chức cán bộ (Khoản 8, 11):* Thông tin người thuộc QĐND, CAND, Cơ yếu được cử đi đào tạo; công tác bảo vệ chính trị nội bộ.

#### `KB-L3-004` — Ba độ mật, thời hạn bảo vệ, tiêu hủy và chuyển đổi máy tính
- **Nguồn dẫn chiếu:** `vn-luat-117-2025` (`117/2025/QH15`), Điều 8; Khoản 3 Điều 10; Điều 12; Điều 19; Khoản 2 Điều 23; Điểm đ Khoản 3 Điều 24; Điều 28.
- **Nội dung chuẩn hóa:**
  - 03 độ mật & thời hạn bảo vệ: **Tuyệt mật** (30 năm), **Tối mật** (20 năm), **Mật** (10 năm) (Điều 8, Điều 19).
  - Nguyên tắc độ mật cao nhất: Tài liệu chứa thông tin có độ mật khác nhau thì xác định theo **độ mật cao nhất** (Khoản 3 Điều 10).
  - Tiêu hủy BMNN phải không làm lộ/mất, làm thay đổi hình dạng/tính năng/nội dung và **không thể khôi phục** (Khoản 2 Điều 23).
  - Chuyển đổi máy tính giữa môi trường Internet và môi trường soạn thảo/lưu giữ BMNN phải do người có thẩm quyền quyết định biện pháp bảo đảm an ninh, an toàn (Điểm đ Khoản 3 Điều 24).
  - Chuyển tiếp: Rà soát sửa đổi danh mục BMNN hoàn thành trước `01/01/2027` (Điều 28).

---

### Nhóm B — Chi tiết thi hành Luật Bảo vệ BMNN (`vn-nd-63-2026`)

#### `KB-L3-005` — Phạm vi điều chỉnh và các điểm dẫn chiếu gián tiếp đã ghi nhận
- **Nguồn dẫn chiếu:** `vn-nd-63-2026` (`63/2026/NĐ-CP`), toàn văn bản (phạm vi xác minh từ `registry/documents.yaml`; các điều được dẫn chiếu gián tiếp qua `vn-tt-115-2026-bqp`).
- **Nội dung chuẩn hóa:**
  - Quy định chi tiết một số điều và biện pháp thi hành Luật Bảo vệ BMNN `117/2025/QH15`.
  - Theo dẫn chiếu của `vn-tt-115-2026-bqp`, Nghị định này có quy định liên quan tại Điều 3 (xác định BMNN, độ mật), Điều 5 (sao, chụp), Điều 12 (tiêu hủy) và Khoản 2 Điều 14 (nội dung báo cáo công tác bảo vệ BMNN).
  - *Lưu ý minh bạch nguồn:* Tệp `corpus/raw/63-ndcp2026.pdf` là bản PDF scan 15 trang chưa OCR/trích xuất toàn văn. **Không suy diễn nội dung chi tiết từng khoản** ngoài phạm vi đã nêu cho đến khi xác minh trực tiếp toàn văn.

---

### Nhóm C — Công tác bảo vệ BMNN trong Bộ Quốc phòng (`vn-tt-115-2026-bqp`)

#### `KB-L3-006` — Xác định độ mật, gửi/nhận văn bản điện tử BMNN và giải pháp cơ yếu
- **Nguồn dẫn chiếu:** `vn-tt-115-2026-bqp` (`115/2026/TT-BQP`), Điều 2 (Khoản 1–6); Điều 3 (Khoản 1–6); Điều 10; Điều 11.
- **Nội dung chuẩn hóa:**
  - Người đứng đầu, cấp phó người đứng đầu cơ quan, đơn vị chịu trách nhiệm xác định BMNN, độ mật và phạm vi lưu hành; ký hiệu dự kiến độ mật viết tắt: `TuM`, `TM`, `M` (Điều 2 Khoản 2, 5c).
  - Văn bản điện tử BMNN gửi, nhận, xử lý trên Hệ thống Quản lý văn bản và Điều hành của BQP **phải được bảo vệ bằng giải pháp bảo mật của ngành cơ yếu** (Điều 3 Khoản 1).
  - Khi chưa đủ điều kiện hạ tầng, cơ yếu, ANM thì gửi/nhận bằng văn bản giấy hoặc hình thức khác theo quy định (Điều 3 Khoản 6).
  - Phân vai: **Cục Cơ yếu/BTTM** triển khai và kiểm tra sản phẩm mật mã (Điều 10); **Bộ Tư lệnh 86** nghiên cứu, đề xuất giải pháp kỹ thuật ANM cho công nghệ, nền tảng số mới liên quan BMNN (Điều 11).

#### `KB-L3-007` — Sao chụp, chuyển giao, bảo quản, tiêu hủy và kiểm tra/báo cáo BMNN
- **Nguồn dẫn chiếu:** `vn-tt-115-2026-bqp` (`115/2026/TT-BQP`), Điều 4; Điều 5; Điều 6; Điều 7; Điều 12–16; Điều 17.
- **Nội dung chuẩn hóa:**
  - Sao, chụp tài liệu/vật chứa BMNN phải đúng thẩm quyền theo từng độ mật (`Tuyệt mật`, `Tối mật`, `Mật`), ghi nhận vào *"Sổ quản lý sao, chụp bí mật nhà nước"*; bản số hóa phải ký số đúng vị trí và thể thức (Điều 4 Khoản 1–4).
  - Chỉ cung cấp, chuyển giao BMNN cho cơ quan, tổ chức, người Việt Nam được giao nhiệm vụ liên quan trực tiếp (Điều 5 Khoản 2).
  - Bản in từ văn bản điện tử BMNN chỉ thực hiện khi có yêu cầu của người có thẩm quyền và phải đóng dấu *"Bản in văn bản điện tử bí mật nhà nước"* (Điều 7 Khoản 3).
  - Tiêu hủy độ `Tuyệt mật` phải thành lập Hội đồng tiêu hủy và lưu đầy đủ hồ sơ (Điều 6 Khoản 3); độ `Tối mật`, `Mật` phải lập danh sách và văn bản đề xuất trình người có thẩm quyền (Điều 6 Khoản 4).
  - Kiểm tra định kỳ **hằng năm hoặc 06 tháng** (và đột xuất) (Điều 15); báo cáo sơ kết năm gửi trước ngày **15/12** hằng năm (số liệu chốt từ 10/12 năm trước đến 09/12 năm báo cáo), báo cáo đột xuất ngay khi xảy ra lộ, mất (Điều 16).
  - Thay thế Thông tư `166/2020/TT-BQP` kể từ ngày `01/10/2026` (Điều 17).

---

### Nhóm D — Chế tài xử phạt vi phạm hành chính (`vn-nd-330-2026`)

#### `KB-L3-008` — Phạm vi chế tài xử phạt vi phạm hành chính ANM và bảo vệ DLCN
- **Nguồn dẫn chiếu:** `vn-nd-330-2026` (`330/2026/NĐ-CP`), toàn văn bản (phạm vi xác minh từ `registry/documents.yaml`).
- **Nội dung chuẩn hóa:**
  - Quy định chế tài xử phạt vi phạm hành chính trong lĩnh vực an ninh mạng (theo Luật `116/2025/QH15`) và bảo vệ dữ liệu cá nhân (theo Luật `91/2025/QH15`).
  - *Lưu ý minh bạch nguồn:* Tệp `corpus/raw/330_2026_nd-cp_19082026-signed.signed.pdf` là bản PDF scan 104 trang (45.6 MB) chưa OCR/trích xuất toàn văn. **Không trích dẫn mức phạt tiền hay số điều/khoản cụ thể** cho đến khi xác minh trực tiếp từ văn bản sau OCR.

---

### Nhóm E — Danh mục BMNN lĩnh vực tài chính (`vn-qd-2165-2026`)

#### `KB-L3-009` — Phạm vi phân loại Danh mục BMNN lĩnh vực tài chính
- **Nguồn dẫn chiếu:** `vn-qd-2165-2026` (`2165/QĐ-TTg`), toàn văn bản (phạm vi xác minh từ `registry/documents.yaml`).
- **Nội dung chuẩn hóa:**
  - Quyết định công khai của Thủ tướng Chính phủ ban hành Danh mục bí mật nhà nước lĩnh vực tài chính (căn cứ Luật Bảo vệ BMNN `117/2025/QH15`). Không chứa nội dung bí mật cụ thể.
  - *Lưu ý minh bạch nguồn:* Tệp `corpus/raw/2165_qdttg_10112026-signed-6-.signed.pdf` là bản PDF scan 5 trang chưa OCR/trích xuất toàn văn. **Chưa liệt kê chi tiết từng mục trong danh mục** cho đến khi đối chiếu trực tiếp toàn văn.

---

## 3. Ví dụ áp dụng (100% dữ liệu giả lập)

- **Tình huống giả lập:** Người dùng soạn thảo tệp dự toán giả lập `du-toan-mau-gia-lap.xlsx` có ghi dòng nhãn `[DỮ LIỆU MẪU - KHÔNG PHẢI SỐ LIỆU THẬT]` với khoản mục minh họa `Mua văn phòng phẩm giả lập: 10.000.000 VNĐ`.
- **Đối chiếu nhanh Tầng 3:**
  1. Nếu tệp chứa **số liệu thật** liên quan ngân sách QP, đấu thầu ANQG hoặc biên chế/quân số, phải DỪNG NGAY việc xử lý trên máy kết nối Internet hoặc công cụ AI trực tuyến (`KB-L3-002`, `KB-L3-003`).
  2. Mọi văn bản điện tử thuộc phạm vi BMNN phải được xử lý trong môi trường đáp ứng yêu cầu mạng LAN độc lập, bảo vệ bằng giải pháp mật mã cơ yếu và tuân thủ quy định sao/chụp/in/tiêu hủy (`KB-L3-001`, `KB-L3-004`, `KB-L3-006`, `KB-L3-007`).
  3. Với mục đích kiểm thử phần mềm hoặc minh họa báo cáo công khai, luôn thay thế bằng **dữ liệu giả lập 100%** như ví dụ trên.
