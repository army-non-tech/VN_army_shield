# Sổ tay bảo trì & mở rộng VN_army_shield

Tài liệu hướng dẫn từng bước để duy trì, cập nhật pháp lý dài hạn và tích hợp thêm AI Agent mới vào repo. Mọi thao tác đều chạy ngoại tuyến (Offline-First).

---

## (a) Cập nhật, bổ sung hoặc thay thế văn bản pháp luật mới

**0 dòng code Python cần sửa.** Toàn bộ danh mục và ma trận độ phủ được điều khiển bằng YAML.

1. **Sàng lọc an toàn trước khi đưa tệp vào repo:**
   - Xác nhận tệp PDF là **văn bản quy phạm pháp luật công khai** (nguồn Công báo / cổng thông tin điện tử chính thức), không chứa dấu mật đóng trên văn bản nghiệp vụ thật hoặc dữ liệu nội bộ.
   - Đặt tệp PDF vào `corpus/raw/` (hoặc `corpus/excluded/` nếu loại trừ khỏi phạm vi).

2. **Tính mã băm `sha256` và số trang:**
   ```powershell
   Get-FileHash -Algorithm SHA256 .\corpus\raw\ten-van-ban-moi.pdf | Select-Object -ExpandProperty Hash
   ```
   (Chuyển chuỗi hex về chữ thường khi ghi vào YAML.)

3. **Cập nhật `registry/documents.yaml`:**
   - Thêm một mục mới vào `documents` với đầy đủ các trường bắt buộc theo [documents.schema.json](../registry/schemas/documents.schema.json) (`id` có tiền tố `vn-`, `number`, `title`, `doc_type`, `issuer`, `issued_date`, `public_source`, `primary_layer`, `cross_cutting_layers`, `status`, `canonical`, `file_path`, `sha256`, `page_count`, `text_extractable`, `relations`, `public_keyword_exception`, `summary`).
   - Nếu văn bản mới **sửa đổi** hoặc **thay thế** văn bản cũ:
     - Thêm phần tử trong `relations` của văn bản mới với `type: amends` hoặc `type: supersedes` và `target_id` trỏ về `doc_id` cũ.
     - Cập nhật `status` của văn bản cũ thành `amended` hoặc `superseded` (giữ lại lịch sử để không gãy tham chiếu cũ).

4. **Ghi nhận quyết định sàng lọc trong `registry/curation-decisions.yaml`:**
   - Thêm một mục tương ứng vào `decisions` với kết quả 4 cổng (`gate1_public_safe` .. `gate4_constitution_aligned`), `decision` (`accepted` / `deferred` / `rejected`), `rationale` và `security_exception_note`.

5. **Kiểm tra & biên dịch lại đầu ra tự động:**
   ```powershell
   $env:PYTHONPATH = "src"
   python -m vnarmy_shield build-adapters
   python -m vnarmy_shield validate --check-adapters
   ```
   Lệnh `build-adapters` sẽ tự cập nhật `knowledge/coverage-matrix.md` và bộ đếm văn bản chuẩn trong các adapter Mức 1.

---

## (b) Bổ sung quy tắc kiểm tra Mức 2, chỉnh trọng số hoặc thêm ngoại lệ văn bản công khai

### 1. Thêm quy tắc kiểm tra Mức 2 (`rules/audit-checks.yaml`)
Thêm một phần tử vào danh sách `checks` tuân theo [rules.schema.json](../registry/schemas/rules.schema.json):

```yaml
  - id: MDS-L2-099
    layer: data_governance
    severity: medium
    title: "Ví dụ quy tắc kiểm tra dữ liệu mẫu"
    description: "Mô tả ngắn gọn nguy cơ cần phát hiện."
    patterns:
      - "(?i)mau_du_lieu_chua_an_danh"
    file_globs:
      - "**/*.csv"
      - "**/*.json"
    legal_citations:
      - doc_id: vn-luat-91-2025
        article: "Nguyên tắc bảo vệ dữ liệu cá nhân"
        clause: null
        note: "Trích dẫn ví dụ — đối chiếu điều khoản cụ thể khi cập nhật chính thức."
    remediation: "Thay bằng dữ liệu giả lập và gắn nhãn mock rõ ràng."
    allow_public_law_exception: false
```

- `id` không được trùng với quy tắc hiện có.
- `legal_citations` bắt buộc có ít nhất 1 mục và `doc_id` phải tồn tại trong `registry/documents.yaml`.

### 2. Điều chỉnh trọng số, mức phạt hoặc ngưỡng xếp loại (`rules/scoring-policy.yaml`)
- Chỉnh `layer_weights` (khuyến nghị tổng 3 tầng bằng `1.0`, ví dụ `0.35 + 0.35 + 0.30`).
- Chỉnh `severity_penalties` (`red_flag`, `high`, `medium`, `low` — số ≥ 0).
- Chỉnh `thresholds` (`pass_min`, `conditional_min` — trong đoạn `[0, 10]`).
- Chỉnh `red_flag_score_cap` (schema khóa trần tối đa là `3.0` để bảo đảm nguyên tắc Red Flag luôn đánh rớt).
- Thêm mẫu `redaction_patterns` mới nếu phát hiện định dạng bí mật/PII mới cần che thành `[REDACTED]`.

### 3. Thêm ngoại lệ từ khóa cho văn bản pháp luật công khai
Các văn bản luật/nghị định/thông tư công khai (ví dụ Luật Bảo vệ bí mật nhà nước `117/2025/QH15`) có chứa thuật ngữ `TUYỆT MẬT`, `TỐI MẬT`, `MẬT` trong ngữ cảnh định nghĩa pháp lý. Để ghi nhận ngoại lệ có kiểm soát:

1. Trong `registry/documents.yaml`, điền trường `public_keyword_exception` cho bản ghi tương ứng:
   ```yaml
   public_keyword_exception:
     approved: true
     reason: "Văn bản quy phạm pháp luật công khai nhắc thuật ngữ độ mật để quy định phân loại."
     keywords:
       - "TUYỆT MẬT"
       - "TỐI MẬT"
       - "MẬT"
   ```
2. Đồng bộ lý do vào `security_exception_note` của bản ghi tương ứng trong `registry/curation-decisions.yaml`.
3. Ở quy tắc Mức 2 liên quan trong `rules/audit-checks.yaml`, chỉ đặt `allow_public_law_exception: true` cho các quy tắc quét dấu độ mật.

### 4. Kiểm tra lại sau mọi thay đổi quy tắc
```powershell
$env:PYTHONPATH = "src"
python -m vnarmy_shield build-adapters
python -m vnarmy_shield validate --check-adapters
```

---

## (c) Tích hợp thêm nền tảng AI Agent mới

Quy trình thêm một adapter Mức 1 (ví dụ nền tảng `example_agent`, biến thể `compact` hoặc `standard`):

1. **Tạo tệp mẫu (`src/vnarmy_shield/templates/example_agent.md.tmpl`):**
   - Dùng cú pháp `string.Template` (`${bien}`), không nhúng toàn văn PDF.
   - Các biến có sẵn do `_build_context()` trong `src/vnarmy_shield/compiler.py` cung cấp:
     - `${schema_version}`, `${compact_max}`, `${standard_max}`
     - `${red_flags_compact}`, `${red_flags_standard}`
     - `${standard_warnings_compact}`, `${standard_warnings_standard}`
     - `${rules_standard}`
     - `${escalation_prompt}`
     - `${scoring_summary}`
     - `${layer_counts_summary}`, `${doc_index_compact}`

2. **Đăng ký đích biên dịch trong `src/vnarmy_shield/compiler.py`:**
   Thêm một phần tử vào tuple `ADAPTER_TARGETS`:
   ```python
   {
       "name": "example_agent",
       "template": "example_agent.md.tmpl",
       "output": "adapters/example_agent/RULES.md",
       "variant": "compact",  # hoặc "standard"
   },
   ```
   - `compact`: giới hạn tối đa **1.000 từ** (`word_limits.compact_max`).
   - `standard`: giới hạn tối đa **2.500 từ** (`word_limits.standard_max`).

3. **Biên dịch, kiểm tra giới hạn từ và xác thực:**
   ```powershell
   $env:PYTHONPATH = "src"
   python -m vnarmy_shield build-adapters
   python -m vnarmy_shield validate --check-adapters
   ```
   Nếu vượt ngưỡng số từ, `compiler.py` sẽ dừng và báo lỗi; hãy rút gọn văn phong template hoặc chuyển biến thể sang `standard`.

4. **Cập nhật bảng hướng dẫn kích hoạt nhanh** trong [README.md](../README.md) để người dùng biết vị trí tệp adapter mới.
