"""Extract plain text from uploaded resume and job-description files."""

import io
import re

from pypdf import PdfReader

from utils.docx_import import DOCX_INSTALL_HINT, docx_available, open_document


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def get_supported_extensions() -> set[str]:
    if docx_available():
        return set(SUPPORTED_EXTENSIONS)
    return {".pdf", ".txt"}


def _extract_pdf_text(data: bytes) -> str:
    reader = PdfReader(io.BytesIO(data))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)


def _extract_docx_text(data: bytes) -> str:
    try:
        document = open_document(io.BytesIO(data))
    except ImportError as exc:
        raise ValueError(str(exc)) from exc
    except Exception as exc:
        raise ValueError(
            "Could not read the Word file. Ensure it is a valid .docx file "
            "(older .doc format is not supported)."
        ) from exc

    lines: list[str] = []

    for paragraph in document.paragraphs:
        text = paragraph.text.strip()
        if text:
            lines.append(text)

    for table in document.tables:
        for row in table.rows:
            for cell in row.cells:
                text = cell.text.strip()
                if text:
                    lines.append(text)

    return "\n".join(lines)


def _extract_txt_text(data: bytes) -> str:
    return data.decode("utf-8", errors="replace")


def extract_text_from_bytes(data: bytes, filename: str) -> str:
    """Return plain text from an uploaded file's bytes."""
    extension = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    allowed = get_supported_extensions()

    if extension not in allowed:
        if extension == ".docx" and not docx_available():
            raise ValueError(DOCX_INSTALL_HINT)
        supported = ", ".join(sorted(allowed))
        raise ValueError(f"Unsupported file type '{extension}'. Supported: {supported}")

    if extension == ".pdf":
        text = _extract_pdf_text(data)
    elif extension == ".docx":
        text = _extract_docx_text(data)
    else:
        text = _extract_txt_text(data)

    text = re.sub(r"\r\n?", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    if not text:
        raise ValueError("The uploaded file appears to be empty or unreadable.")
    return text
