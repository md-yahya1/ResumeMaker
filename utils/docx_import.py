"""Safe imports for the python-docx package (import name: docx)."""

DOCX_INSTALL_HINT = (
    "Word (.docx) support requires the **python-docx** package.\n\n"
    "Run:\n"
    "```\n"
    "pip install python-docx\n"
    "```\n\n"
    "If you previously installed the wrong package, run:\n"
    "```\n"
    "pip uninstall docx\n"
    "pip install python-docx\n"
    "```"
)


def docx_available() -> bool:
    try:
        _load_document_class()
        return True
    except ImportError:
        return False


def _load_document_class():
    try:
        from docx import Document
    except ImportError as exc:
        raise ImportError(DOCX_INSTALL_HINT) from exc

    module_file = getattr(Document, "__module__", "")
    if not module_file.startswith("docx."):
        raise ImportError(DOCX_INSTALL_HINT)

    return Document


def open_document(source):
    """Open a DOCX file from a path or binary stream."""
    document_class = _load_document_class()
    return document_class(source)


def load_docx_export_modules():
    """Import symbols used by the DOCX resume exporter."""
    try:
        from docx import Document
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.shared import Inches, Pt
    except ImportError as exc:
        raise ImportError(DOCX_INSTALL_HINT) from exc

    return Document, Pt, Inches, WD_ALIGN_PARAGRAPH
