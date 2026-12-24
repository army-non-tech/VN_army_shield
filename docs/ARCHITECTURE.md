# Kiến trúc VN_army_shield

Tài liệu mô tả kiến trúc 4 lớp hướng dữ liệu (data-driven), luồng biên dịch một chiều, hợp đồng 5 JSON Schema, mô hình chấm điểm Mức 2 và chính sách che dữ liệu nhạy cảm.

## 1. Kiến trúc 4 lớp hướng dữ liệu

Mọi hành vi của công cụ và gói adapter đều bắt nguồn từ dữ liệu có cấu trúc (YAML + JSON Schema), giúp cập nhật pháp lý dài hạn mà không phải sửa mã nguồn Python.

| Lớp | Thành phần chính | Trách nhiệm |
| --- | --- | --- |
| **Lớp 1 — Nguồn chân lý duy nhất (SSOT)** | `registry/documents.yaml`, `registry/curation-decisions.yaml`, `registry/schemas/*.schema.json`, `rules/core-shield.yaml`, `rules/audit-checks.yaml`, `rules/scoring-policy.yaml`, `corpus/raw/` | Lưu trữ danh mục văn bản chuẩn, quyết định sàng lọc 4 cổng, hợp đồng lược đồ, quy tắc Mức 1/Mức 2 và chính sách chấm điểm/che dữ liệu. |
| **Lớp 2 — Core Engine (`src/vnarmy_shield/`)** | `models.py`, `registry.py`, `corpus_sync.py`, `compiler.py`, `scanner.py`, `scorer.py`, `redaction.py`, `reporter.py`, `cli.py` | Xác thực toàn vẹn kho (SHA-256, schema, tham chiếu chéo), đồng bộ PDF mới cục bộ (`sync-corpus` / `cap_nhat_van_ban.bat`), biên dịch adapter Mức 1, quét dự án chỉ đọc, chấm điểm thang 10, che dữ liệu nhạy cảm và kết xuất báo cáo. |
| **Lớp 3 — Generated Adapters & Matrix** | `adapters/*` (6 tệp), `SKILL.md` (bản 1-file đa Chatbot), `knowledge/coverage-matrix.md`, `corpus/raw/DANH_MUC_VAN_BAN.md` | Gói cấu hình Mức 1 gọn nhẹ cho từng AI Agent/Chatbot, ma trận độ phủ và bảng danh mục sắp xếp theo ngày ban hành sinh tự động từ `registry/documents.yaml`. Không chỉnh sửa tay. |
| **Lớp 4 — On-demand Audit (Mức 2)** | CLI `vnarmy_shield audit` → `AuditReport` (Markdown / JSON) | Chỉ chạy khi người dùng chủ động yêu cầu hoặc đồng ý nâng cấp từ Mức 1; xuất kết quả kèm trích dẫn pháp lý và hướng khắc phục. |

## 2. Sơ đồ luồng dữ liệu 1 chiều

```mermaid
flowchart LR
    subgraph L1["Lớp 1: SSOT (YAML / JSON Schema / PDF công khai)"]
        DOCS["registry/documents.yaml"]
        CUR["registry/curation-decisions.yaml"]
        CORE["rules/core-shield.yaml"]
        CHECKS["rules/audit-checks.yaml"]
        POLICY["rules/scoring-policy.yaml"]
        SCHEMAS["registry/schemas/*.schema.json"]
    end

    subgraph L2["Lớp 2: Core Engine (Python CLI Offline)"]
        REG["registry.py (validate / lookup)"]
        COMP["compiler.py + templates/"]
        SCAN["scanner.py + redaction.py"]
        SCORE["scorer.py + reporter.py"]
    end

    subgraph L3["Lớp 3: Đầu ra sinh tự động"]
        ADAPT["adapters/* (6 tệp) + SKILL.md"]
        MATRIX["knowledge/coverage-matrix.md"]
    end

    subgraph L4["Lớp 4: Kiểm toán Mức 2 (On-demand)"]
        TARGET["Dự án mục tiêu (read-only)"]
        REPORT["Báo cáo Markdown / JSON"]
    end

    SCHEMAS --> REG
    DOCS --> REG
    CUR --> REG
    DOCS --> COMP
    CORE --> COMP
    POLICY --> COMP
    COMP --> ADAPT
    REG --> MATRIX

    CHECKS --> SCAN
    POLICY --> SCAN
    TARGET --> SCAN
    SCAN --> SCORE
    POLICY --> SCORE
    SCORE --> REPORT
```

> [!IMPORTANT]
> `compiler.py` **chỉ đọc** `rules/core-shield.yaml`, `rules/scoring-policy.yaml` và metadata trong `registry/documents.yaml`. Toàn văn PDF trong `corpus/raw/` **không bao giờ** bị nạp vào các tệp adapter Mức 1.

## 3. Hợp đồng 5 JSON Schema (`registry/schemas/`)

Mọi tệp YAML lõi và báo cáo JSON đều bị khóa cấu trúc chặt bằng JSON Schema Draft 2020-12:

| Tệp Schema | Đối tượng xác thực | Ràng buộc cốt lõi |
| --- | --- | --- |
| `documents.schema.json` | `registry/documents.yaml` | Bắt buộc có `schema_version`, `layers` (≥ 3 tầng), `documents`. Mỗi bản ghi phải có `id` khớp `^vn-[a-z0-9-]+$`, `sha256` 64 ký tự hex, `primary_layer` thuộc 3 tầng hợp lệ, `status` ∈ `{effective, amended, superseded, deferred}`, `relations`, `public_keyword_exception`, `summary`. `additionalProperties: false`. |
| `curation-decisions.schema.json` | `registry/curation-decisions.yaml` | Ghi nhận quyết định sàng lọc (`accepted`, `deferred`, `rejected`), ngày rà soát (`YYYY-MM-DD`), mã `sha256`, 4 cờ cổng (`gate1_public_safe`, `gate2_layer_non_overlap`, `gate3_metadata_traceable`, `gate4_constitution_aligned`), `rationale` và `security_exception_note`. |
| `rules.schema.json` | `rules/core-shield.yaml` & `rules/audit-checks.yaml` | Dùng `oneOf` để xác thực cả hai tệp: (1) `coreShield` khóa `word_limits` (`compact_max` ≤ 1000, `standard_max` ≤ 2500), `level1.{rules, red_flags, standard_warnings, escalation_prompt}`; (2) `auditChecks` khóa từng quy tắc Mức 2 kèm `patterns`, `file_globs`, ít nhất 1 `legal_citations`, `remediation` và `allow_public_law_exception`. |
| `scoring-policy.schema.json` | `rules/scoring-policy.yaml` | Khóa `layer_weights` (mỗi tầng trong `[0, 1]`), `severity_penalties`, `thresholds` (`pass_min`, `conditional_min`), `red_flag_score_cap` (tối đa `3`), `na_layer_rebalance` và `redaction_patterns`. |
| `audit-report.schema.json` | Báo cáo JSON từ `vnarmy_shield audit --format json` | Khóa đầy đủ `coverage` (`scanned_files`, `unscanned_files`, `coverage_ratio`, `unscanned_list`), `layer_scores` (3 tầng), `red_flag_triggered`, `red_flag_reasons`, `total_score` ∈ `[0, 10]`, `verdict` ∈ `{pass, conditional, fail}`, `findings` và `remediations`. |

## 4. Mô hình chấm điểm Mức 2 (`src/vnarmy_shield/scorer.py`)

Cấu hình hiện hành trong `rules/scoring-policy.yaml`:

- **Trọng số 3 tầng mặc định:**
  - `technical_infrastructure` (Hạ tầng kỹ thuật): **0.35 (35%)**
  - `data_governance` (Quản trị dữ liệu): **0.35 (35%)**
  - `security_regulations` (Quy định an ninh): **0.30 (30%)**
- **Chuẩn hóa khi có tầng `N/A` (`na_layer_rebalance: true`):**
  - Người dùng có thể loại trừ tầng không áp dụng bằng `--na-layer <layer_id>`.
  - Không cho phép đánh dấu cả 3 tầng là `N/A`.
  - Trọng số hiệu lực của mỗi tầng còn lại được tính lại theo công thức:
    `effective_weight(layer) = raw_weight(layer) / sum(raw_weight of applicable_layers)`.
- **Điểm từng tầng (thang 0–10):**
  - Bắt đầu ở `10.0`, trừ điểm theo mức độ mỗi phát hiện (`finding`) thuộc tầng đó:
    - `red_flag`: `-10.0`
    - `high`: `-2.0`
    - `medium`: `-0.8`
    - `low`: `-0.3`
  - Giới hạn kết quả trong đoạn `[0.0, 10.0]`, làm tròn 2 chữ số thập phân.
- **Tổng điểm, Red Flag & Xếp loại:**
  - Tổng điểm cơ sở là trung bình có trọng số của các tầng áp dụng: `sum(effective_weight * clamped_score)`.
  - Nếu có **bất kỳ** phát hiện mức `red_flag`: bật `red_flag_triggered = true`, khống chế **`total_score = min(total_score, 3.0)`** và ép `verdict = "fail"`.
  - Nếu không có `red_flag`:
    - `pass`: `total_score >= 8.5`
    - `conditional`: `6.0 <= total_score < 8.5`
    - `fail`: `total_score < 6.0`
- **Tỷ lệ bao phủ quét:** `coverage_ratio = scanned_files / (scanned_files + unscanned_files)` (bằng `1.0` nếu không có tệp nào). Các tệp không quét được (nhị phân, vượt giới hạn dung lượng, lỗi đọc) luôn được liệt kê trong `unscanned_list`.

## 5. Chính sách che dữ liệu nhạy cảm (Redaction)

Để tránh rò rỉ thứ cấp trong báo cáo đầu ra, `src/vnarmy_shield/redaction.py` áp dụng bộ biểu thức chính quy từ `redaction_patterns` trong `rules/scoring-policy.yaml` (hoặc `DEFAULT_REDACTION_PATTERNS` dự phòng) trước khi xuất trích dẫn (`excerpt`):

- Khóa riêng tư (`PRIVATE KEY`), khóa API (`sk-...`, `AKIA...`, `AIza...`), `Bearer` token và biến mật khẩu/token được gán giá trị.
- Số CCCD/CMND, số điện thoại Việt Nam.
- Địa chỉ IPv4 nội bộ (`10.x.x.x`, `172.16–31.x.x`, `192.168.x.x`).
- Tọa độ địa lý, số liệu quân số/biên chế và số liệu dự toán/ngân sách thực tế.
- Toàn bộ đoạn khớp bị thay bằng `[REDACTED]`, gộp khoảng trắng thừa và **cắt ngắn tối đa 160 ký tự** (`MAX_EXCERPT_LENGTH = 160`).
