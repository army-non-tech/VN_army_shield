## Mô tả thay đổi

- Mục đích PR (thêm/cập nhật văn bản pháp luật, bổ sung quy tắc Mức 1/2, sửa lỗi, hay thêm adapter Agent mới):
- Liên kết Issue liên quan (nếu có):

## Checklist 4 Cổng Kiểm soát Bắt buộc (`VN_army_shield`)

- [ ] **Cổng 1 (Public-Only & Zero-Classified):** Xác nhận **100% tài liệu công khai chính thức**; KHÔNG chứa dấu độ mật, văn bản nội bộ, dữ liệu thật của đơn vị hay đường dẫn máy cá nhân; KHÔNG commit tệp `.pdf`.
- [ ] **Cổng 2 (3 Tầng & Chống chồng chéo):** Đã xếp đúng 1 tầng chính, khai báo quan hệ (`guides`/`details`/`amends`/`supersedes`) rõ ràng; nếu thay thế văn bản cũ đã chuyển bản cũ sang `status: superseded` và `canonical: false`.
- [ ] **Cổng 3 (Đồng bộ SSOT):** Đã chạy `python -m vnarmy_shield build-adapters` nếu có thay đổi trong `registry/`, `rules/` hoặc `templates/`.
- [ ] **Cổng 4 (Kiểm chứng tự động):** Đã chạy và đạt 100% PASS cả hai lệnh:
  - `python -m vnarmy_shield validate --no-sha256 --check-adapters`
  - `pytest -v`
