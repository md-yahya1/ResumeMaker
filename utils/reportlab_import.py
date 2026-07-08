"""Safe imports for the reportlab PDF library."""

REPORTLAB_INSTALL_HINT = (
    "PDF export requires the **reportlab** package.\n\n"
    "Run:\n"
    "```\n"
    "pip install reportlab\n"
    "```"
)


def reportlab_available() -> bool:
    try:
        _load_reportlab_modules()
        return True
    except ImportError:
        return False


def _load_reportlab_modules():
    try:
        from reportlab.lib import colors
        from reportlab.lib.enums import TA_CENTER
        from reportlab.lib.pagesizes import letter
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.lib.units import inch
        from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer
    except ImportError as exc:
        raise ImportError(REPORTLAB_INSTALL_HINT) from exc

    return (
        SimpleDocTemplate,
        Paragraph,
        Spacer,
        getSampleStyleSheet,
        ParagraphStyle,
        letter,
        inch,
        colors,
        TA_CENTER,
    )
