from pathlib import Path

from models.resume import Resume
from exporters.json_exporter import export_resume_json
from exporters.docx_exporter import export_resume_docx
from exporters.pdf_exporter import export_resume_pdf


class ResumeExporter:
    """
    Unified exporter for Resume objects to multiple formats.
    Supports JSON, DOCX (Word), and PDF formats.
    """

    def __init__(self, output_dir: str | Path = "output"):
        """
        Initialize the exporter with output directory.
        
        Args:
            output_dir: Base directory for all exports
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def export_all(self, resume: Resume, filename_prefix: str = "resume") -> dict[str, Path]:
        """
        Export resume to all formats (JSON, DOCX, PDF).
        
        Args:
            resume: Resume object to export
            filename_prefix: Prefix for output filenames (without extension)
            
        Returns:
            Dictionary with format as key and output path as value
        """
        results = {}
        
        try:
            json_path = self.export_json(resume, filename_prefix)
            results['json'] = json_path
        except Exception as e:
            results['json'] = f"Error: {str(e)}"
        
        try:
            docx_path = self.export_docx(resume, filename_prefix)
            results['docx'] = docx_path
        except Exception as e:
            results['docx'] = f"Error: {str(e)}"
        
        try:
            pdf_path = self.export_pdf(resume, filename_prefix)
            results['pdf'] = pdf_path
        except Exception as e:
            results['pdf'] = f"Error: {str(e)}"
        
        return results

    def export_json(self, resume: Resume, filename_prefix: str = "resume") -> Path:
        """Export resume to JSON format."""
        output_path = self.output_dir / "json" / f"{filename_prefix}.json"
        return export_resume_json(resume, output_path)

    def export_docx(self, resume: Resume, filename_prefix: str = "resume") -> Path:
        """Export resume to DOCX format."""
        output_path = self.output_dir / "docx" / f"{filename_prefix}.docx"
        return export_resume_docx(resume, output_path)

    def export_pdf(self, resume: Resume, filename_prefix: str = "resume") -> Path:
        """Export resume to PDF format."""
        output_path = self.output_dir / "pdf" / f"{filename_prefix}.pdf"
        return export_resume_pdf(resume, output_path)
