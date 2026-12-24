"""Offline-first corpus synchronizer and Markdown catalog generator for VN_army_shield."""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import yaml

from vnarmy_shield.models import DocumentRecord
from vnarmy_shield.registry import load_documents

_CLASSIFIED_WARNING_RE = re.compile(
    r"\b(?:TUYỆT\s+MẬT|TỐI\s+MẬT|LƯU\s+HÀNH\s+NỘI\s+BỘ|INTERNAL\s+USE\s+ONLY)\b",
    re.IGNORECASE,
)
_DOC_NUMBER_RE = re.compile(
    r"(?i)\b(\d{1,5}/\d{4}/(?:QH\d{1,2}|NĐ-CP|TT-BQP|TT-[A-ZĐ]+|QĐ-TTg|QĐ-[A-ZĐ]+)|\d{1,5}/(?:QĐ-TTg|QĐ-[A-ZĐ]+))\b"
)
_VN_DATE_RE = re.compile(
    r"(?i)ngày\s+(\d{1,2})\s+tháng\s+(\d{1,2})\s+năm\s+(\d{4})"
)
_ISO_OR_DMY_RE = re.compile(r"\b(\d{2})[/-](\d{2})[/-](\d{4})\b")
_FILENAME_DMY_RE = re.compile(r"(?<!\d)(\d{2})(\d{2})(20\d{2})(?!\d)")
_YEAR_RE = re.compile(r"\b(20\d{2})\b")


@dataclass(frozen=True)
class SyncResult:
    added_docs: tuple[str, ...]
    changed_hash_files: tuple[str, ...]
    classified_warnings: tuple[str, ...]
    catalog_path: Path
    total_catalog_items: int


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _slugify_id(filename_stem: str, existing_ids: set[str]) -> str:
    cleaned = re.sub(r"[^a-z0-9]+", "-", filename_stem.lower()).strip("-")
    if not cleaned:
        cleaned = "doc"
    base_id = f"vn-pdf-{cleaned}" if not cleaned.startswith("vn-") else cleaned
    candidate = base_id
    suffix = 2
    while candidate in existing_ids:
        candidate = f"{base_id}-{suffix}"
        suffix += 1
    existing_ids.add(candidate)
    return candidate


def _inspect_pdf(pdf_path: Path) -> tuple[int, bool, str]:
    """Read page count and up to 3 pages of text locally if pdfplumber is installed."""
    try:
        import pdfplumber  # type: ignore[import-not-found]
    except Exception:
        return 1, False, ""

    try:
        with pdfplumber.open(str(pdf_path)) as pdf:
            page_count = max(1, len(pdf.pages))
            chunks: list[str] = []
            for page in pdf.pages[:3]:
                txt = (page.extract_text() or "").strip()
                if txt:
                    chunks.append(txt)
            sample_text = "\n".join(chunks)
            return page_count, bool(sample_text.strip()), sample_text
    except Exception:
        return 1, False, ""


def _header_before_can_cu(text: str) -> str:
    """Return only the document header before 'Căn cứ' to avoid matching cited laws."""
    m = re.search(r"(?im)^\s*căn\s+cứ\b", text)
    return text[: m.start()] if m else text[:1000]


def _infer_number_from_filename(filename_stem: str) -> str | None:
    m_tt = re.match(r"(?i)^TT\s*(\d{1,4})[._-](\d{4})[._-]?([A-ZĐ]+)$", filename_stem)
    if m_tt:
        return f"{m_tt.group(1)}/{m_tt.group(2)}/TT-{m_tt.group(3).upper()}"
    m_qd = re.match(r"(?i)^QD\s*(\d{1,5})[._-]?(TTg|[A-ZĐ]+)$", filename_stem)
    if m_qd:
        suffix = "TTg" if m_qd.group(2).lower() == "ttg" else m_qd.group(2).upper()
        return f"{m_qd.group(1)}/QĐ-{suffix}"
    m_nd = re.match(r"(?i)^(?:ND|NĐ)?(\d{1,4})[._-](\d{4})[._-]?(?:ND|NĐ)[._-]?CP", filename_stem)
    if m_nd:
        return f"{m_nd.group(1)}/{m_nd.group(2)}/NĐ-CP"
    return None


def _infer_doc_type_and_issuer(number: str, filename: str, text: str) -> tuple[str, str]:
    header = _header_before_can_cu(text)
    combined = f"{number} {filename} {header}".lower()
    if "tt-bqp" in combined or "bqp" in filename.lower():
        return "circular", "Bộ Quốc phòng"
    if "tt-" in combined or "thông tư" in header.lower():
        return "circular", "Cơ quan ban hành (cần bổ sung)"
    if "qđ-ttg" in combined or "qd-ttg" in combined or "qdttg" in combined or "ttg" in filename.lower():
        return "decision", "Thủ tướng Chính phủ"
    if "qđ-" in combined or "quyết định" in header.lower():
        return "decision", "Cơ quan ban hành (cần bổ sung)"
    if "nđ-cp" in combined or "nd-cp" in combined or "ndcp" in combined or "nghị định" in header.lower():
        return "decree", "Chính phủ"
    if "qh" in combined or "luat" in filename.lower() or "luật" in header.lower():
        return "law", "Quốc hội"
    return "standard", "Cơ quan ban hành (cần bổ sung)"


def _extract_issued_date(filename: str, text: str) -> str:
    m_vn = _VN_DATE_RE.search(text[:2500])
    if m_vn:
        day, month, year = int(m_vn.group(1)), int(m_vn.group(2)), int(m_vn.group(3))
        if 1 <= month <= 12 and 1 <= day <= 31:
            return f"{year:04d}-{month:02d}-{day:02d}"

    m_dmy = _ISO_OR_DMY_RE.search(text[:1500])
    if m_dmy:
        day, month, year = int(m_dmy.group(1)), int(m_dmy.group(2)), int(m_dmy.group(3))
        if 1 <= month <= 12 and 1 <= day <= 31:
            return f"{year:04d}-{month:02d}-{day:02d}"

    m_fn = _FILENAME_DMY_RE.search(filename)
    if m_fn:
        day, month, year = int(m_fn.group(1)), int(m_fn.group(2)), int(m_fn.group(3))
        if 1 <= month <= 12 and 1 <= day <= 31:
            return f"{year:04d}-{month:02d}-{day:02d}"

    m_year = _YEAR_RE.search(filename) or _YEAR_RE.search(text[:1000])
    if m_year:
        return m_year.group(1)

    return str(date.today().year)


def _extract_number_and_title(filename_stem: str, text: str) -> tuple[str, str]:
    header = _header_before_can_cu(text)
    m_num = _DOC_NUMBER_RE.search(header)
    if m_num:
        number = m_num.group(1)
    else:
        number = _infer_number_from_filename(filename_stem) or filename_stem

    title = f"[Cần bổ sung trích yếu] {filename_stem}"
    if header:
        lines = [line.strip() for line in header.splitlines() if line.strip()]
        for idx, line in enumerate(lines[:25]):
            upper = re.sub(r"\s+", " ", line).upper()
            if any(
                upper.startswith(prefix)
                for prefix in ("LUẬT", "NGHỊ ĐỊNH", "THÔNG TƯ", "THÔNG T Ư", "QUYẾT ĐỊNH", "CHỈ THỊ")
            ):
                collected = [re.sub(r"(?i)THÔNG\s+T\s*ư", "Thông tư", line)]
                for follow in lines[idx + 1 : idx + 4]:
                    if follow.startswith("_") or follow.upper().startswith(("CĂN CỨ", "THỦ TƯỚNG", "BỘ TRƯỞNG")):
                        break
                    collected.append(follow)
                title = re.sub(r"\s+", " ", " ".join(collected))[:220]
                break
    return number, title


def _date_sort_key(issued_date: str, number: str) -> tuple[int, int, int, str]:
    parts = issued_date.strip().split("-")
    try:
        year = int(parts[0])
    except (ValueError, IndexError):
        year = 9999
    month = int(parts[1]) if len(parts) >= 2 and parts[1].isdigit() else 0
    day = int(parts[2]) if len(parts) >= 3 and parts[2].isdigit() else 0
    return (year, month, day, number.casefold())


def _format_vn_date(issued_date: str) -> str:
    parts = issued_date.strip().split("-")
    if len(parts) == 3:
        return f"{parts[2]}/{parts[1]}/{parts[0]}"
    if len(parts) == 2:
        return f"{parts[1]}/{parts[0]}"
    return issued_date.strip()


def _escape_md_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def render_raw_catalog_markdown(documents: list[DocumentRecord], raw_dir: Path) -> str:
    """Render corpus/raw/DANH_MUC_VAN_BAN.md sorted by issued_date with STT starting at 1."""
    raw_pdf_names = {p.name for p in raw_dir.glob("*.pdf")} if raw_dir.is_dir() else set()
    selected: list[DocumentRecord] = []
    for doc in documents:
        if not doc.file_path.startswith("corpus/raw/"):
            continue
        fname = Path(doc.file_path).name
        if not raw_pdf_names or fname in raw_pdf_names:
            selected.append(doc)

    selected.sort(key=lambda d: _date_sort_key(d.issued_date, d.number))

    lines: list[str] = [
        "# Danh mục văn bản trong `corpus/raw`",
        "",
        "> Tệp được sinh tự động bởi `cap_nhat_van_ban.bat` (`python -m vnarmy_shield sync-corpus`), sắp xếp tăng dần theo **Ngày ban hành**.",
        "",
        "| STT | Số/Ký hiệu | Ngày ban hành | Trích yếu |",
        "| ---: | --- | :---: | --- |",
    ]
    for idx, doc in enumerate(selected, start=1):
        num = _escape_md_cell(doc.number)
        dt = _escape_md_cell(_format_vn_date(doc.issued_date))
        title = _escape_md_cell(doc.title)
        lines.append(f"| {idx} | `{num}` | {dt} | {title} |")

    lines.extend(
        [
            "",
            f"**Tổng số văn bản:** {len(selected)}",
            "",
        ]
    )
    return "\n".join(lines)


def sync_raw_corpus(repo_root: Path) -> SyncResult:
    """Scan corpus/raw/*.pdf locally, register new PDFs as deferred, and update DANH_MUC_VAN_BAN.md."""
    repo_root = Path(repo_root).resolve()
    raw_dir = repo_root / "corpus" / "raw"
    if not raw_dir.is_dir():
        raise FileNotFoundError(f"Không tìm thấy thư mục: {raw_dir}")

    docs_yaml_path = repo_root / "registry" / "documents.yaml"
    decisions_yaml_path = repo_root / "registry" / "curation-decisions.yaml"

    with docs_yaml_path.open("r", encoding="utf-8") as fh:
        docs_data: dict[str, Any] = yaml.safe_load(fh) or {}
    with decisions_yaml_path.open("r", encoding="utf-8") as fh:
        decisions_data: dict[str, Any] = yaml.safe_load(fh) or {}

    doc_entries: list[dict[str, Any]] = list(docs_data.get("documents", []))
    decision_entries: list[dict[str, Any]] = list(decisions_data.get("decisions", []))

    existing_by_path = {str(d["file_path"]): d for d in doc_entries}
    existing_ids = {str(d["id"]) for d in doc_entries}
    existing_decision_paths = {
        str(d["stored_path"]) for d in decision_entries if d.get("stored_path")
    }

    added_docs: list[str] = []
    changed_hash_files: list[str] = []
    classified_warnings: list[str] = []

    for pdf_path in sorted(raw_dir.glob("*.pdf"), key=lambda p: p.name.casefold()):
        rel_path = f"corpus/raw/{pdf_path.name}"
        file_hash = _sha256_file(pdf_path)

        if rel_path in existing_by_path:
            expected_hash = str(existing_by_path[rel_path].get("sha256", ""))
            if expected_hash and expected_hash != file_hash:
                changed_hash_files.append(rel_path)
            continue

        page_count, text_extractable, sample_text = _inspect_pdf(pdf_path)
        has_classified_hit = bool(sample_text and _CLASSIFIED_WARNING_RE.search(sample_text))
        if has_classified_hit:
            classified_warnings.append(pdf_path.name)

        number, title = _extract_number_and_title(pdf_path.stem, sample_text)
        issued_date = _extract_issued_date(pdf_path.name, sample_text)
        doc_type, issuer = _infer_doc_type_and_issuer(number, pdf_path.name, sample_text)
        doc_id = _slugify_id(pdf_path.stem, existing_ids)

        new_doc_record: dict[str, Any] = {
            "id": doc_id,
            "number": number,
            "title": title,
            "doc_type": doc_type,
            "issuer": issuer,
            "issued_date": issued_date,
            "public_source": "Cần xác minh nguồn công khai chính thức trước khi duyệt canonical",
            "primary_layer": "security_regulations",
            "cross_cutting_layers": [],
            "status": "deferred",
            "canonical": False,
            "file_path": rel_path,
            "sha256": file_hash,
            "page_count": page_count,
            "text_extractable": text_extractable,
            "relations": [],
            "public_keyword_exception": None,
            "summary": (
                f"Văn bản PDF mới phát hiện tự động ({page_count} trang, "
                f"{'trích xuất được text' if text_extractable else 'bản PDF scan'}); "
                "đang ở trạng thái deferred chờ rà soát 4 cổng trước khi đưa vào bộ chuẩn."
            ),
        }
        doc_entries.append(new_doc_record)
        added_docs.append(f"{doc_id} ({pdf_path.name})")

        if rel_path not in existing_decision_paths:
            decision_entries.append(
                {
                    "source_filename": pdf_path.name,
                    "stored_path": rel_path,
                    "doc_id": doc_id,
                    "sha256": file_hash,
                    "decision": "deferred",
                    "primary_layer": "security_regulations",
                    "gates": {
                        "gate1_public_safe": not has_classified_hit,
                        "gate2_layer_non_overlap": False,
                        "gate3_metadata_traceable": False,
                        "gate4_constitution_aligned": False,
                    },
                    "rationale": (
                        "Tệp PDF mới được nạp tự động bởi sync-corpus; tạm đặt deferred để người dùng "
                        "kiểm tra nguồn công khai, ngày ban hành, trích yếu và phân tầng trước khi kích hoạt."
                    ),
                    "security_exception_note": (
                        "CẢNH BÁO: phát hiện từ khóa độ mật/nội bộ trong text trích xuất — cần xác minh thủ công."
                        if has_classified_hit
                        else None
                    ),
                }
            )

    if added_docs:
        docs_data["documents"] = doc_entries
        decisions_data["decisions"] = decision_entries
        decisions_data["review_date"] = date.today().isoformat()

        with docs_yaml_path.open("w", encoding="utf-8") as fh:
            yaml.safe_dump(docs_data, fh, allow_unicode=True, sort_keys=False)
        with decisions_yaml_path.open("w", encoding="utf-8") as fh:
            yaml.safe_dump(decisions_data, fh, allow_unicode=True, sort_keys=False)

    _, updated_documents = load_documents(repo_root)
    catalog_md = render_raw_catalog_markdown(updated_documents, raw_dir)
    catalog_path = raw_dir / "DANH_MUC_VAN_BAN.md"
    catalog_path.write_text(catalog_md, encoding="utf-8")

    total_items = sum(
        1
        for d in updated_documents
        if d.file_path.startswith("corpus/raw/")
        and (raw_dir / Path(d.file_path).name).is_file()
    )

    return SyncResult(
        added_docs=tuple(added_docs),
        changed_hash_files=tuple(changed_hash_files),
        classified_warnings=tuple(classified_warnings),
        catalog_path=catalog_path,
        total_catalog_items=total_items,
    )
