# Hướng dẫn Đóng góp (Contributing to `VN_army_shield`)

Cảm ơn bạn đã quan tâm đóng góp cho **`VN_army_shield`** — kho lưu trữ văn bản công khai và Tấm khiên bảo mật quân sự 2 mức dành cho các AI Agent!

> [!CAUTION]
> **NGUYÊN TẮC BẤT KHẢ XÂM PHẠM (PUBLIC-ONLY & ZERO-CLASSIFIED):**
> - **TUYỆT ĐỐI KHÔNG** gửi lên Issue hoặc Pull Request bất kỳ tài liệu nào có dấu độ mật (*Tuyệt mật*, *Tối mật*, *Mật*), văn bản lưu hành nội bộ chưa công bố công khai, sơ đồ mạng thật, địa chỉ IP nội bộ thật, số liệu tài chính/quân số thật hoặc danh xưng đơn vị cụ thể.
> - Mọi ví dụ, test fixture và kịch bản minh họa **PHẢI dùng 100% dữ liệu giả lập**.
> - Không commit tệp `.pdf` dung lượng lớn vào Git (đã được loại trừ trong `.gitignore`); chỉ đóng góp siêu dữ liệu chuẩn hóa, trích yếu điều khoản công khai, quy tắc kiểm tra và mã nguồn.

## 1. Bạn có thể đóng góp những gì?

1. **Đề xuất bổ sung / cập nhật văn bản pháp luật công khai mới** (Luật, Nghị định, Quyết định, Thông tư BQP, hoặc tiêu chuẩn công khai quốc tế như ISO/IEC 15408) thông qua mẫu Issue *Đề xuất bổ sung văn bản pháp luật*.
2. **Đánh dấu văn bản sửa đổi / hết hiệu lực** (`amended`, `superseded`) để giữ kho luôn là nguồn chuẩn duy nhất (`canonical`).
3. **Cải thiện quy tắc Tấm khiên Mức 1 / Mức 2** (`rules/core-shield.yaml`, `rules/audit-checks.yaml`, `rules/scoring-policy.yaml`) để tăng độ chính xác và giảm cảnh báo nhầm (false positive).
4. **Hỗ trợ thêm nền tảng AI Agent mới** trong `src/vnarmy_shield/templates/` và `compiler.py`.
5. **Báo lỗi hoặc góp ý tài liệu** qua GitHub Issues.

## 2. Quy trình 4 cổng kiểm soát trước khi mở Pull Request

Chi tiết kỹ thuật từng bước xem tại [docs/EXTENDING.md](docs/EXTENDING.md). Trước khi tạo PR, vui lòng đảm bảo:

1. **Cổng 1 — Tính công khai & An toàn dữ liệu:** Văn bản có nguồn công khai chính thức (Cổng TTĐT Chính phủ, Công báo, Quốc hội, Bộ Quốc phòng) và 0 thông tin nhạy cảm thật.
2. **Cổng 2 — Phân tầng & Chống chồng chéo:** Xếp đúng 1 tầng chính (`technical_infrastructure`, `data_governance`, hoặc `security_regulations`), không trùng phạm vi cùng cấp; nếu thay thế văn bản cũ phải chuyển bản cũ sang `status: superseded`, `canonical: false`.
3. **Cổng 3 — Đồng bộ SSOT & Adapters:** Nếu sửa `registry/` hoặc `rules/`, chạy lại lệnh biên dịch:
   ```powershell
   $env:PYTHONPATH = "src"
   python -m vnarmy_shield build-adapters
   ```
4. **Cổng 4 — Kiểm chứng tự động đạt 100%:**
   ```powershell
   $env:PYTHONPATH = "src"
   python -m vnarmy_shield validate --no-sha256 --check-adapters
   pytest -v
   ```

## 3. Giấy phép

Mọi đóng góp được hợp nhất vào `VN_army_shield` đều được phát hành theo giấy phép **MIT** ([LICENSE](LICENSE)).
