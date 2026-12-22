# Feature Specification: Kho lưu trữ Bảo mật quân sự (Military Defense Security Repository)

**Feature Branch**: `001-military-security-repo`

**Created**: 2026-12-22

**Status**: Draft

**Input**: User description: "Xây dựng kho lưu trữ mã nguồn (repo) chuyên về Bảo mật quân sự (Military Defense Security) đáp ứng yêu cầu đặc thù và ưu tiên tuyệt đối các tài liệu công khai, việc lựa chọn văn bản cần tránh chồng chéo mà vẫn bao phủ được ba tầng: Hạ tầng kỹ thuật, Quản trị dữ liệu và Quy định an ninh. Kho vận hành như một 'tấm khiên' bảo vệ 2 mức xuyên suốt quá trình sử dụng các AI Agent phổ biến (Claude, Gemini, ChatGPT, Antigravity, Codex...): Mức 1 chạy ngầm với lượng ngữ cảnh nhỏ để phát cảnh báo sớm; Mức 2 chỉ kích hoạt khi có sự đồng ý của người dùng để soát xét toàn dự án, đối chiếu văn bản, chấm điểm trên thang 10 và gợi ý cải thiện."

## Clarifications

### Session 2026-12-22

- Q: Cơ chế đóng gói và tích hợp "tấm khiên" bảo vệ 2 mức trên nhiều nền tảng Agent (Claude, Gemini, ChatGPT, Antigravity, Codex...)? → A: Đa cấu hình đóng gói sẵn cho từng nền tảng Agent từ một nguồn quy tắc lõi duy nhất, kết hợp bộ kiểm tra cục bộ tự động chạy ngoại tuyến để hỗ trợ Mức 2 soát xét toàn bộ dự án.
- Q: Cách tính thang điểm 10 ở Mức 2 để phản ánh tuân thủ trên 3 tầng bảo mật? → A: Chấm điểm riêng theo 3 tầng (Hạ tầng kỹ thuật, Quản trị dữ liệu, Quy định an ninh) rồi tổng hợp ra thang 10; áp dụng quy tắc điểm liệt (Red Flag) tự động khống chế tổng điểm ở mức không đạt (≤ 3/10) kèm cảnh báo Đỏ nếu phát hiện vi phạm lằn ranh đỏ (lộ tài liệu mật, dữ liệu thật của đơn vị hoặc vi phạm điều cấm cứng).
- Q: Cách xử lý khi người dùng chọn "Bỏ qua" trước cảnh báo ở Mức 1 giữa cảnh báo thông thường và cảnh báo lằn ranh đỏ? → A: Phân cấp quyền bỏ qua — cảnh báo nhẹ/trung bình cho phép bỏ qua ngay trong 1 bước; cảnh báo lằn ranh đỏ (dấu mật, dữ liệu thật) bắt buộc xác nhận rõ lý do (ví dụ: khẳng định là dữ liệu giả lập hoặc văn bản công khai) trước khi tiếp tục.
- Q: Ngưỡng dung lượng ngữ cảnh tối đa cho gói quy tắc Mức 1 chạy ngầm? → A: Linh hoạt theo nền tảng với 2 biến thể — bản rút gọn cực nhỏ (≤ 1.000 từ) cho các Agent có giới hạn cấu hình ngắn và bản tiêu chuẩn (≤ 2.500 từ) cho các Agent hỗ trợ tệp quy tắc dự án; không nạp toàn văn văn bản luật ở Mức 1.
- Q: Hình thức trình bày và lưu trữ báo cáo sau khi Mức 2 hoàn tất soát xét toàn dự án? → A: Luôn hiển thị trực tiếp bảng điểm 3 tầng, cờ Red Flag, danh sách lỗi kèm điều/khoản gốc và gợi ý cải thiện ngay trong hội thoại; chỉ lưu thành tệp báo cáo cục bộ khi người dùng đồng ý hoặc yêu cầu lưu vết.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Phân loại, chuẩn hóa hồ sơ và bảo toàn tài liệu công khai theo ba tầng (Priority: P1)

Người quản trị kho tiếp nhận các văn bản quy phạm pháp luật và tài liệu tiêu chuẩn công khai (bao gồm bộ 16 văn bản khởi đầu hiện có) để đưa vào kho lưu trữ có cấu trúc thống nhất. Mỗi văn bản được lập một hồ sơ siêu dữ liệu đầy đủ (số hiệu, tên văn bản, cơ quan ban hành, ngày ban hành, nguồn công khai xác thực, tình trạng hiệu lực, tầng chính và các nhãn liên tầng), đồng thời tệp văn bản gốc công khai được giữ nguyên vẹn ở trạng thái chỉ đọc làm nguồn đối chiếu.

**Why this priority**: Đây là nền tảng cốt lõi của kho lưu trữ. Nếu không có cấu trúc phân tầng rõ ràng và hồ sơ chuẩn hóa, mọi hoạt động sàng lọc chống chồng chéo và tra cứu sau này đều không thể thực hiện nhất quán.

**Independent Test**: Có thể kiểm thử độc lập bằng cách nạp một tập mẫu gồm tối thiểu 3 văn bản công khai đại diện cho 3 tầng khác nhau, sau đó kiểm tra rằng mỗi văn bản có đủ hồ sơ siêu dữ liệu bắt buộc, được xếp đúng vào một tầng chính, và bản gốc không bị chỉnh sửa nội dung.

**Acceptance Scenarios**:

1. **Given** một văn bản quy phạm pháp luật công khai hợp lệ, **When** người quản trị đăng ký văn bản đó vào kho lưu trữ, **Then** hệ thống lưu giữ bản gốc ở trạng thái chỉ đọc tách biệt với hồ sơ mô tả và gán đúng một tầng chính trong ba tầng (*Hạ tầng kỹ thuật*, *Quản trị dữ liệu*, *Quy định an ninh*).
2. **Given** một văn bản có nội dung liên quan đến nhiều tầng (ví dụ vừa quy định bảo vệ dữ liệu vừa quy định trách nhiệm an ninh), **When** người quản trị phân loại văn bản đó, **Then** văn bản được gán chính xác một tầng chính theo trọng tâm điều chỉnh và được gắn thêm các nhãn liên tầng để không bỏ sót khi tra cứu.
3. **Given** một văn bản thiếu thông tin bắt buộc (như không rõ nguồn công khai hoặc thiếu tình trạng hiệu lực), **When** người quản trị gửi yêu cầu đưa vào kho, **Then** hệ thống từ chối tiếp nhận và chỉ rõ các trường thông tin còn thiếu.

---

### User Story 2 - Sàng lọc chống chồng chéo và quản lý vòng đời hiệu lực văn bản (Priority: P1)

Người tuyển chọn nội dung rà soát danh mục văn bản hiện có hoặc đánh giá một văn bản đề xuất mới để đảm bảo kho lưu trữ tinh gọn, không chứa nhiều văn bản trùng phạm vi điều chỉnh ở cùng cấp hiệu lực, đồng thời phản ánh đúng chuỗi thứ bậc pháp lý (văn bản gốc và văn bản hướng dẫn chi tiết) và chỉ định rõ nguồn chuẩn ưu tiên khi có sửa đổi, thay thế.

**Why this priority**: Tránh chồng chéo mà vẫn phủ kín 3 tầng là yêu cầu trọng tâm của bài toán. Nếu để tồn tại văn bản trùng lặp hoặc hết hiệu lực không được gắn nhãn, người tra cứu sẽ áp dụng sai quy định.

**Independent Test**: Có thể kiểm thử độc lập bằng cách chạy quy trình đánh giá chồng chéo trên một bộ văn bản có chứa: (a) hai văn bản cùng cấp trùng phạm vi, (b) một chuỗi Luật → Nghị định → Thông tư bổ trợ nhau, và (c) một văn bản mới thay thế văn bản cũ; xác nhận hệ thống phân biệt chính xác cả 3 trường hợp.

**Acceptance Scenarios**:

1. **Given** kho đang có một văn bản còn hiệu lực cho một chủ đề cụ thể, **When** người tuyển chọn đề xuất thêm một văn bản khác cùng cấp điều chỉnh cùng phạm vi mà không bổ sung quy định mới, **Then** quy trình sàng lọc đánh dấu cảnh báo trùng lặp và đề xuất loại trừ hoặc hợp nhất tham chiếu.
2. **Given** một chuỗi văn bản có quan hệ thứ bậc pháp lý (Luật, Nghị định hướng dẫn, Thông tư quy định chi tiết), **When** người tuyển chọn khai báo quan hệ liên kết giữa chúng, **Then** cả ba văn bản được chấp nhận là bổ trợ hợp lệ (không bị coi là chồng chéo) và thể hiện rõ mối quan hệ cấp trên – cấp dưới.
3. **Given** một văn bản mới sửa đổi hoặc thay thế văn bản đã có trong kho, **When** người tuyển chọn cập nhật vòng đời hiệu lực, **Then** văn bản cũ được chuyển trạng thái sang `amended` hoặc `superseded`, liên kết trực tiếp tới văn bản thay thế, và văn bản mới được đánh dấu là nguồn chuẩn ưu tiên (`canonical`).

---

### User Story 3 - Cổng kiểm soát tính công khai và ngăn chặn rò rỉ thông tin nhạy cảm (Priority: P1)

Trước khi bất kỳ văn bản, bản trích yếu, ma trận tuân thủ hay ví dụ minh họa nào được chấp nhận vào kho lưu trữ, cổng kiểm soát an toàn thực hiện kiểm tra bắt buộc để xác nhận tính công khai của nguồn tài liệu và phát hiện sớm các dấu hiệu thông tin mật, văn bản lưu hành nội bộ hoặc dữ liệu thực tế của đơn vị.

**Why this priority**: Nguyên tắc bảo mật quân sự và bảo vệ bí mật nhà nước là yêu cầu bất khả xâm phạm (NON-NEGOTIABLE) trong Hiến pháp dự án; một sai sót rò rỉ dữ liệu nhạy cảm có thể gây rủi ro pháp lý và an ninh nghiêm trọng.

**Independent Test**: Có thể kiểm thử độc lập bằng cách đưa vào các mẫu thử giả lập chứa dấu hiệu nhạy cảm (dấu độ mật, nhãn lưu hành nội bộ, tên đơn vị cụ thể, số liệu giả định có gắn nhãn nội bộ) và xác nhận cổng kiểm soát chặn 100% các trường hợp vi phạm kèm lý do rõ ràng.

**Acceptance Scenarios**:

1. **Given** một tài liệu hoặc bản ghi trích yếu chứa từ khóa chỉ dấu độ mật (*Tuyệt mật*, *Tối mật*, *Mật*) hoặc nhãn *Lưu hành nội bộ*, **When** người đóng góp gửi kiểm duyệt trước khi lưu vào kho, **Then** cổng kiểm soát tự động chặn việc tiếp nhận và phát cảnh báo mức nghiêm trọng.
2. **Given** một ví dụ cấu hình hoặc kịch bản minh họa tuân thủ, **When** đi qua cổng kiểm soát, **Then** nội dung chỉ được chấp nhận khi sử dụng dữ liệu giả lập rõ ràng và không chứa thông tin định danh cá nhân thật, thông tin mạng nội bộ thật hoặc khóa bí mật.
3. **Given** một văn bản quy phạm pháp luật công khai hợp lệ nhưng trích dẫn từ khóa nhạy cảm trong bối cảnh định nghĩa pháp lý (ví dụ tên *Luật Bảo vệ bí mật nhà nước*), **When** cổng kiểm soát phát hiện từ khóa nhạy cảm, **Then** hệ thống yêu cầu xác nhận ngoại lệ có ghi vết lý do và nguồn công khai xác thực thay vì tự động bỏ qua.

---

### User Story 4 - Tra cứu ngoại tuyến, kiểm tra độ bao phủ ba tầng và truy xuất nguồn gốc (Priority: P2)

Cán bộ kỹ thuật, quản trị dữ liệu hoặc người kiểm toán làm việc trong môi trường mạng cách ly (không có Internet) sử dụng kho lưu trữ để tra cứu quy định theo từng tầng bảo mật, kiểm tra bức tranh bao phủ tổng thể của 3 tầng, và truy xuất từ mỗi yêu cầu/khuyến nghị về đúng số hiệu văn bản, điều, khoản, điểm gốc.

**Why this priority**: Mang lại giá trị sử dụng thực tế hằng ngày trong môi trường đặc thù quân sự (ngoại tuyến), giúp người dùng nhanh chóng áp dụng đúng văn bản còn hiệu lực mà không phải tự tìm kiếm thủ công trên nhiều tệp rời rạc.

**Independent Test**: Có thể kiểm thử độc lập trên một máy hoàn toàn ngắt kết nối mạng bằng cách tra cứu theo từng tầng, lọc các văn bản còn hiệu lực (`effective`), xem bảng tổng hợp độ bao phủ 3 tầng và mở dẫn chiếu tới điều, khoản cụ thể của văn bản gốc.

**Acceptance Scenarios**:

1. **Given** kho lưu trữ được sao chép sang một máy tính hoàn toàn ngoại tuyến, **When** người dùng duyệt danh mục và tra cứu theo tầng (*Hạ tầng kỹ thuật*, *Quản trị dữ liệu*, hoặc *Quy định an ninh*), **Then** toàn bộ danh mục, trích yếu, quan hệ thứ bậc và liên kết nội bộ hoạt động đầy đủ mà không cần truy cập Internet.
2. **Given** người dùng cần kiểm tra xem kho có bị thiếu hụt ở tầng nào không, **When** người dùng xem báo cáo tổng quan bao phủ 3 tầng, **Then** hệ thống hiển thị rõ số lượng văn bản còn hiệu lực theo từng tầng chính, các văn bản liên tầng và cảnh báo nếu bất kỳ tầng nào chưa có văn bản hiệu lực.
3. **Given** một quy tắc hoặc mục kiểm tra tuân thủ được tổng hợp trong kho, **When** người dùng kiểm tra nguồn gốc của mục đó, **Then** mục kiểm tra hiển thị đầy đủ mã văn bản, số hiệu chính thức, điều, khoản, điểm tương ứng và dẫn chiếu trực tiếp đến hồ sơ văn bản gốc.

---

### User Story 5 - Tấm khiên bảo vệ 2 mức xuyên suốt trên các AI Agent phổ biến (Priority: P1)

Người dùng tích hợp kho lưu trữ như một "tấm khiên" bảo mật vào AI Agent đang sử dụng (Claude, Gemini, ChatGPT, Antigravity, Codex...) thông qua gói cấu hình tương thích sẵn. Trong suốt quá trình làm việc, **Mức 1** chạy ngầm với lượng ngữ cảnh nhỏ để phát hiện sớm dấu hiệu nạp tệp dữ liệu thật, thông tin nhạy cảm hoặc ý tưởng/thiết kế sai phạm quy định, lập tức cảnh báo để người dùng chọn **bỏ qua** hoặc **nâng lên Mức 2**. Khi người dùng chủ động đồng ý kích hoạt **Mức 2**, hệ thống kết hợp bộ kiểm tra cục bộ ngoại tuyến và đối chiếu trực tiếp bộ văn bản 3 tầng để soát xét toàn bộ dự án, chấm điểm tuân thủ trên thang điểm 10 và đề xuất phương án cải thiện cụ thể.

**Why this priority**: Đây là cơ chế mang lại giá trị bảo vệ thực chiến liên tục cho người dùng khi làm việc với các AI Agent hằng ngày, biến kho văn bản tĩnh thành lớp phòng thủ chủ động 2 tầng.

**Independent Test**: Có thể kiểm thử độc lập bằng cách nạp gói cấu hình Mức 1 vào một phiên làm việc của Agent, thử đưa vào một yêu cầu chứa dấu hiệu dữ liệu thật hoặc vi phạm quy định để xác nhận cảnh báo sớm xuất hiện; sau đó xác nhận người dùng có thể chọn bỏ qua hoặc đồng ý chạy Mức 2 để nhận kết quả soát xét toàn dự án kèm điểm trên thang 10 và gợi ý khắc phục.

**Acceptance Scenarios**:

1. **Given** người dùng đã kích hoạt gói cấu hình Mức 1 trên một AI Agent được hỗ trợ, **When** người dùng làm việc bình thường mà không có dấu hiệu vi phạm, **Then** tấm khiên chạy ngầm không làm gián đoạn luồng công việc và chỉ tiêu tốn lượng ngữ cảnh nhỏ.
2. **Given** Mức 1 đang chạy ngầm trong phiên làm việc, **When** phát hiện dấu hiệu nạp tệp dữ liệu thật, dữ liệu nhạy cảm hoặc ý tưởng/kiến trúc có nguy cơ sai phạm, **Then** tấm khiên phát cảnh báo rõ ràng và hỏi người dùng muốn **bỏ qua** hay **kích hoạt Mức 2**.
3. **Given** người dùng chưa đồng ý kích hoạt Mức 2, **When** Mức 1 phát cảnh báo, **Then** hệ thống TUYỆT ĐỐI KHÔNG tự ý quét toàn bộ dự án.
4. **Given** người dùng đồng ý kích hoạt Mức 2, **When** quá trình soát xét toàn bộ dự án hoàn tất (có hỗ trợ từ bộ kiểm tra cục bộ ngoại tuyến), **Then** hệ thống trả về điểm đánh giá trên thang điểm 10, đối chiếu rõ ràng với các văn bản 3 tầng liên quan và đưa ra gợi ý cải thiện cụ thể.

---

### Edge Cases

- **Văn bản hết hiệu lực một phần**: Xử lý thế nào khi một văn bản mới chỉ bãi bỏ hoặc sửa đổi một số điều khoản của văn bản cũ? Hệ thống phải cho phép gắn trạng thái `amended`, liệt kê rõ các điều khoản bị sửa đổi/bãi bỏ và trỏ sang văn bản sửa đổi mà không loại bỏ phần nội dung còn hiệu lực.
- **Văn bản đa tầng không rõ trọng tâm**: Khi một văn bản phủ đều cả 2 hoặc 3 tầng (ví dụ Luật An ninh mạng), quy tắc phân tầng phải chỉ định rõ tiêu chí chọn tầng chính (theo mục tiêu quản lý chủ đạo) và gắn đủ nhãn liên tầng để tránh tạo bản sao văn bản ở nhiều thư mục khác nhau.
- **Tệp văn bản gốc công khai có dung lượng lớn hoặc dạng ảnh quét (scan)**: Kho phải tách biệt siêu dữ liệu/trích yếu nhẹ với tệp gốc dung lượng lớn, đồng thời ghi nhận trạng thái khả năng tìm kiếm toàn văn của tệp gốc để không làm gián đoạn việc tra cứu ngoại tuyến.
- **Trùng tên tệp hoặc sai lệch số hiệu văn bản**: Khi nạp văn bản mới có số hiệu gần giống hoặc khác quy ước đặt tên tệp so với bản đã có, quy trình sàng lọc phải đối chiếu theo mã chuẩn hóa (số hiệu + năm ban hành + loại văn bản) để phát hiện trùng lặp chính xác.
- **Cảnh báo nhầm (false positive) từ bộ lọc từ khóa mật**: Các văn bản luật công khai về bảo vệ bí mật nhà nước tất yếu chứa các cụm từ như "Tuyệt mật", "Tối mật", "Mật"; cơ chế kiểm soát phải hỗ trợ quy trình duyệt ngoại lệ có minh chứng nguồn công khai để không làm tắc nghẽn văn bản hợp lệ nhưng vẫn ngăn lọt tài liệu mật thật.
- **Tệp không thể đọc nội dung khi thẩm định Mức 2**: Khi dự án được kiểm toán chứa tệp nhị phân, tệp mã hóa, PDF dạng ảnh quét (scan) hoặc tệp vượt ngưỡng đọc, Mức 2 phải liệt kê rõ các tệp này vào mục *Chưa kiểm tra được (Unscanned)* kèm tỷ lệ bao phủ quét, TUYỆT ĐỐI KHÔNG mặc định đánh giá là an toàn.
- **Tầng bảo mật không áp dụng (N/A) cho dự án đặc thù**: Nếu dự án được kiểm toán không có thành phần thuộc một tầng (ví dụ dự án chỉ soạn thảo văn bản hành chính, không có hạ tầng kỹ thuật), Mức 2 cho phép đánh dấu tầng đó là `N/A` và tự động chuẩn hóa lại trọng số giữa các tầng còn lại theo đúng tỷ lệ tương ứng, nhưng vẫn áp dụng đầy đủ quy tắc điểm liệt (Red Flag).
- **Suy giảm an toàn trên Agent trình duyệt (không có quyền chạy cục bộ)**: Khi Mức 2 chạy trên nền tảng Agent web không kết nối được với bộ kiểm tra cục bộ ngoại tuyến, hệ thống phải thông báo rõ giới hạn phạm vi (chỉ đánh giá các tệp/nội dung người dùng cung cấp trực tiếp), vẫn xuất đủ cấu trúc điểm 3 tầng thang 10 và khuyến nghị chạy bổ sung bộ kiểm tra cục bộ để đạt độ phủ toàn dự án.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Kho lưu trữ PHẢI tổ chức danh mục tri thức theo đúng ba tầng cốt lõi: **Hạ tầng kỹ thuật**, **Quản trị dữ liệu**, và **Quy định an ninh**, đảm bảo mỗi tầng có không gian quản lý và chỉ mục riêng biệt.
- **FR-002**: Mọi văn bản được tiếp nhận vào kho PHẢI có hồ sơ siêu dữ liệu chuẩn gồm tối thiểu các trường: mã định danh duy nhất, số hiệu văn bản, tên đầy đủ, loại văn bản (Luật, Nghị định, Quyết định, Thông tư, Tiêu chuẩn công khai), cơ quan ban hành, ngày ban hành, nguồn công khai xác thực, tầng chính, nhãn liên tầng, trạng thái hiệu lực (`effective`, `amended`, `superseded`) và mức độ ưu tiên chuẩn (`canonical`).
- **FR-003**: Kho lưu trữ PHẢI bảo toàn tệp văn bản gốc công khai ở trạng thái chỉ đọc (không chỉnh sửa nội dung gốc), lưu kèm mã kiểm chứng toàn vẹn trong hồ sơ siêu dữ liệu để phát hiện mọi thay đổi trái phép, và tách biệt rõ ràng với các tệp dẫn xuất (hồ sơ siêu dữ liệu, bản trích yếu, ma trận tuân thủ).
- **FR-004**: Kho lưu trữ PHẢI cung cấp quy trình và tiêu chí sàng lọc chống chồng chéo nhằm phát hiện các văn bản trùng phạm vi điều chỉnh ở cùng cấp hiệu lực, đồng thời cho phép khai báo quan hệ thứ bậc hợp lệ (văn bản hướng dẫn, quy định chi tiết, sửa đổi, bổ sung, thay thế) giữa các văn bản.
- **FR-005**: Khi đánh giá bộ văn bản khởi đầu hiện có trong thư mục dự án, quy trình tuyển chọn PHẢI lập báo cáo quyết định cho từng văn bản (tiếp nhận, xếp tầng, gộp tham chiếu hay loại trừ do chồng chéo/hết hiệu lực/không đủ điều kiện công khai) kèm lý do minh bạch.
- **FR-006**: Kho lưu trữ PHẢI tích hợp cổng kiểm soát an toàn trước khi ghi nhận thay đổi để phát hiện và chặn các dấu hiệu tài liệu mật, văn bản lưu hành nội bộ, thông tin định danh thật của đơn vị/cá nhân hoặc dữ liệu nhạy cảm không công khai.
- **FR-007**: Cổng kiểm soát an toàn PHẢI hỗ trợ cơ chế xác nhận ngoại lệ có ghi vết lý do cho các văn bản quy phạm pháp luật công khai hợp lệ nhưng chứa thuật ngữ nhạy cảm trong văn bản quy định.
- **FR-008**: Kho lưu trữ PHẢI cung cấp góc nhìn tổng hợp độ bao phủ ba tầng, thể hiện số lượng văn bản còn hiệu lực ở mỗi tầng, các văn bản liên tầng và cảnh báo khoảng trống nếu một tầng không có văn bản đại diện còn hiệu lực.
- **FR-009**: Mọi trích yếu, yêu cầu kỹ thuật hoặc mục kiểm tra tuân thủ được xây dựng trong kho PHẢI gắn dẫn chiếu truy xuất nguồn gốc đến đúng số hiệu văn bản, điều, khoản và điểm tương ứng của văn bản gốc.
- **FR-010**: Toàn bộ chức năng duyệt danh mục, tra cứu theo tầng, lọc theo trạng thái hiệu lực, kiểm tra chồng chéo và kiểm soát an toàn PHẢI vận hành hoàn toàn ngoại tuyến (Offline-First) mà không yêu cầu kết nối Internet hay dịch vụ trực tuyến bên ngoài.
- **FR-011**: Mọi ví dụ minh họa, mẫu cấu hình và dữ liệu kiểm thử trong kho PHẢI sử dụng dữ liệu giả lập rõ ràng, không gắn với hệ thống, mạng lưới hoặc đơn vị quân sự cụ thể nào.
- **FR-012**: Kho lưu trữ PHẢI cung cấp cơ chế bảo vệ **Mức 1 (chạy ngầm, ngữ cảnh nhỏ)** hoạt động xuyên suốt phiên làm việc của AI Agent để phát hiện sớm dấu hiệu nạp dữ liệu thật, thông tin nhạy cảm hoặc ý tưởng/thiết kế sai phạm, đồng thời dừng lại hỏi người dùng quyết định **bỏ qua** hay **nâng lên Mức 2**; trong đó cảnh báo nhẹ/trung bình cho phép bỏ qua trong 1 bước, còn cảnh báo lằn ranh đỏ (dấu mật, văn bản nội bộ, dữ liệu thật) PHẢI yêu cầu người dùng xác nhận rõ lý do (chỉ áp dụng cho trường hợp cảnh báo nhầm khi khẳng định là dữ liệu giả lập hoặc văn bản công khai; tuyệt đối không dùng để hợp thức hóa việc đưa tài liệu mật vào kho lưu trữ hay lên AI trực tuyến).
- **FR-013**: Kho lưu trữ PHẢI cung cấp cơ chế thẩm định **Mức 2 (soát xét toàn dự án)** CHỈ kích hoạt sau khi có sự đồng ý rõ ràng của người dùng, tiến hành quét toàn bộ dự án, đối chiếu với bộ văn bản 3 tầng, chấm điểm riêng từng tầng và tổng hợp ra thang điểm 10 theo trọng số mặc định (**Hạ tầng kỹ thuật 35%**, **Quản trị dữ liệu 35%**, **Quy định an ninh 30%**; tự động chuẩn hóa lại tỷ lệ nếu có tầng `N/A`), phân ngưỡng rõ ràng (**8.5–10.0**: Đạt chuẩn an toàn; **6.0–8.4**: Đạt có điều kiện — Cần khắc phục; **< 6.0**: Không đạt), đồng thời áp dụng quy tắc điểm liệt (**Red Flag**, tự động khống chế tổng điểm ≤ 3.0/10 kèm cảnh báo Đỏ) khi xảy ra bất kỳ điều kiện cấm cứng nào: (a) tồn tại tài liệu mang dấu độ mật hoặc nhãn lưu hành nội bộ chưa được xác minh công khai, (b) chứa dữ liệu thật của đơn vị quân sự/cá nhân chưa ẩn danh, hoặc (c) có hành vi truyền tải dữ liệu nhạy cảm ra dịch vụ trực tuyến trái quy định hay vô hiệu hóa cơ chế bảo vệ bắt buộc.
- **FR-014**: Kho lưu trữ PHẢI đóng gói sẵn bộ cấu hình/chỉ dẫn tương thích cho nhiều nền tảng AI Agent phổ biến (tối thiểu 5 nền tảng mục tiêu giai đoạn 1: Claude, Gemini, ChatGPT, Antigravity, Codex) được sinh/đồng bộ từ một nguồn quy tắc lõi duy nhất, cung cấp 2 biến thể dung lượng cho Mức 1 (bản rút gọn ≤ 1.000 từ cho Agent giới hạn ngắn và bản tiêu chuẩn ≤ 2.500 từ cho Agent hỗ trợ tệp quy tắc dự án, không nạp toàn văn văn bản luật ở Mức 1), kết hợp với bộ kiểm tra cục bộ tự động chạy ngoại tuyến để hỗ trợ Mức 2 soát xét nhất quán toàn bộ dự án (và thông báo suy giảm phạm vi an toàn khi chạy trên Agent web không có bộ kiểm tra cục bộ).
- **FR-015**: Khi Mức 2 hoàn tất soát xét, hệ thống PHẢI trình bày trực tiếp bảng điểm chi tiết theo 3 tầng, trạng thái cờ điểm liệt (Red Flag), tỷ lệ bao phủ quét (kèm danh sách tệp chưa kiểm tra được nếu có), danh sách phát hiện đối chiếu điều/khoản gốc và gợi ý cải thiện cụ thể ngay trong hội thoại; hệ thống CHỈ lưu báo cáo thành tệp cục bộ khi người dùng yêu cầu hoặc đồng ý rõ ràng, PHẢI che/lược bỏ giá trị dữ liệu nhạy cảm trong mọi trích đoạn báo cáo để tránh rò rỉ thứ cấp, và TUYỆT ĐỐI KHÔNG tự ý sửa đổi mã nguồn dự án trong quá trình thẩm định.

### Key Entities *(include if feature involves data)*

- **Văn bản công khai (Public Document)**: Đại diện cho một văn bản pháp lý hoặc tiêu chuẩn kỹ thuật công khai được xem xét hoặc lưu trữ; gồm mã định danh, số hiệu, tên, loại văn bản, cơ quan ban hành, ngày ban hành, nguồn công khai xác thực, trạng thái hiệu lực, dấu hiệu nguồn chuẩn ưu tiên và liên kết tới tệp gốc chỉ đọc.
- **Tầng bảo mật (Security Layer)**: Đại diện cho một trong ba trụ cột bắt buộc (*Hạ tầng kỹ thuật*, *Quản trị dữ liệu*, *Quy định an ninh*); gồm định nghĩa phạm vi điều chỉnh, tiêu chí xếp loại và danh sách văn bản thuộc tầng chính hoặc liên tầng.
- **Quan hệ văn bản (Document Relationship)**: Biểu diễn mối liên kết có hướng giữa hai văn bản, gồm loại quan hệ (`guides` – hướng dẫn thi hành, `details` – quy định chi tiết, `amends` – sửa đổi/bổ sung, `supersedes` – thay thế, `overlaps` – chồng chéo phạm vi) và ghi chú phạm vi điều khoản liên quan.
- **Quyết định sàng lọc (Curation Decision)**: Ghi nhận kết quả thẩm định một văn bản qua 4 cổng kiểm soát chất lượng (tính công khai & an toàn, phân tầng & chống chồng chéo, chuẩn hóa siêu dữ liệu, tuân thủ Hiến pháp), gồm trạng thái quyết định (`accepted`, `deferred`, `rejected`), lý do và ghi vết ngoại lệ an toàn (nếu có).
- **Mục yêu cầu / Trích yếu tuân thủ (Compliance Reference Item)**: Đơn vị tri thức được đúc kết từ văn bản gốc để phục vụ áp dụng thực tế; liên kết bắt buộc tới mã văn bản gốc, điều/khoản/điểm cụ thể và tầng bảo mật áp dụng.
- **Báo cáo thẩm định Mức 2 (Level-2 Audit Report)**: Kết quả soát xét toàn bộ dự án khi người dùng kích hoạt Mức 2; gồm điểm thành phần theo từng tầng (Hạ tầng kỹ thuật, Quản trị dữ liệu, Quy định an ninh), cờ điểm liệt (Red Flag), tổng điểm trên thang 10, danh sách phát hiện đối chiếu điều/khoản gốc và danh mục gợi ý cải thiện ưu tiên.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% văn bản được chấp nhận vào kho lưu trữ đều có nguồn công khai xác thực và vượt qua cổng kiểm soát an toàn với 0 trường hợp lọt tài liệu mật, văn bản lưu hành nội bộ hoặc thông tin đơn vị thật.
- **SC-002**: Cả ba tầng (*Hạ tầng kỹ thuật*, *Quản trị dữ liệu*, *Quy định an ninh*) đều đạt mức bao phủ tối thiểu 100% (mỗi tầng có ít nhất một văn bản còn hiệu lực được gắn làm nguồn chuẩn ưu tiên) và 0 cặp văn bản cùng cấp trùng lặp phạm vi chưa được xử lý.
- **SC-003**: 100% bộ văn bản khởi đầu (16 tệp hiện có trong thư mục dự án) được thẩm định đầy đủ và có quyết định sàng lọc rõ ràng (tiếp nhận theo tầng hoặc loại trừ/lưu vết lý do).
- **SC-004**: 100% các mục trích yếu hoặc yêu cầu tuân thủ trong kho truy xuất được chính xác đến số hiệu văn bản và điều/khoản gốc trong vòng dưới 1 phút khi thao tác hoàn toàn ngoại tuyến.
- **SC-005**: Người dùng mới có thể tìm đúng văn bản chuẩn còn hiệu lực cho một câu hỏi thuộc bất kỳ tầng nào trong vòng dưới 2 phút trên máy tính không có kết nối Internet.
- **SC-006**: Thời gian thẩm định và bổ sung một văn bản công khai mới vào kho (bao gồm kiểm tra an toàn, kiểm tra chồng chéo và gắn siêu dữ liệu) hoàn tất trong vòng dưới 10 phút với đầy đủ bằng chứng qua 4 cổng kiểm soát.
- **SC-007**: Gói quy tắc Mức 1 đạt đúng ngưỡng gọn nhẹ trên mọi nền tảng mục tiêu (≤ 1.000 từ cho bản rút gọn và ≤ 2.500 từ cho bản tiêu chuẩn), phát cảnh báo sớm khi gặp dấu hiệu rủi ro mà không tự ý kích hoạt Mức 2 khi chưa được người dùng đồng ý.
- **SC-008**: 100% báo cáo thẩm định Mức 2 trả về đầy đủ điểm thành phần 3 tầng, tổng điểm thang 10 (có khống chế ≤ 3/10 khi dính Red Flag), dẫn chiếu chính xác điều/khoản gốc cho từng phát hiện và gợi ý cải thiện khả thi mà không tự ý tạo tệp hoặc sửa mã nguồn khi chưa được phép.

## Assumptions

- **Phạm vi văn bản giai đoạn 1**: Giai đoạn đầu tập trung vào hệ thống văn bản quy phạm pháp luật Việt Nam công khai (Luật, Nghị định, Quyết định của Thủ tướng, Thông tư của Bộ Quốc phòng) hiện có trong thư mục dự án; cấu trúc phân tầng và siêu dữ liệu được thiết kế mở để có thể bổ sung các tiêu chuẩn công khai quốc tế (như ISO/IEC 15408) ở các giai đoạn sau mà không phá vỡ cấu trúc hiện tại.
- **Đối tượng sử dụng chính**: Cán bộ phụ trách an toàn thông tin, kỹ sư hệ thống/dữ liệu và người kiểm toán tuân thủ làm việc trong môi trường hạn chế hoặc không có kết nối Internet.
- **Nguồn xác thực công khai**: Tính công khai của văn bản được xác nhận dựa trên việc văn bản được ban hành công khai trên Cổng Thông tin điện tử Chính phủ, Công báo, Quốc hội hoặc cổng thông tin chính thức của Bộ Quốc phòng và không mang dấu độ mật hay chỉ dẫn lưu hành nội bộ.
- **Quản lý dung lượng bản gốc**: Kho lưu trữ hỗ trợ lưu giữ bản gốc PDF công khai ở trạng thái chỉ đọc tách biệt với lớp siêu dữ liệu/trích yếu nhẹ; trường hợp cần đồng bộ lên môi trường giới hạn dung lượng, lớp siêu dữ liệu và trích yếu vẫn phải đọc và tra cứu độc lập được.
- **Không xử lý dữ liệu vận hành thực tế**: Bản thân kho lưu trữ chỉ chứa tài liệu công khai và dữ liệu giả lập, không thu thập hay lưu trữ dữ liệu nghiệp vụ thực tế của đơn vị. Khi người dùng kích hoạt Tấm khiên Mức 1/Mức 2 trên dự án riêng của mình, mọi xử lý kiểm tra phải thực hiện cục bộ; nếu phát hiện dấu hiệu dữ liệu mật hoặc dữ liệu thật trên máy kết nối Internet, Tấm khiên khuyến cáo dừng đưa dữ liệu vào AI trực tuyến và chuyển sang dữ liệu giả lập hoặc môi trường ngoại tuyến.
