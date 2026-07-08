from pathlib import Path

from models.resume import Resume
from utils.docx_import import load_docx_export_modules


def export_resume_docx(resume: Resume, output_path: str | Path) -> Path:
    """
    Export resume to DOCX (Word) format.
    
    Args:
        resume: Resume object to export
        output_path: Path where DOCX file will be saved
        
    Returns:
        Path to the generated DOCX file
    """
    Document, Pt, Inches, WD_ALIGN_PARAGRAPH = load_docx_export_modules()

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    doc = Document()
    
    # Header - Personal Info
    header = doc.add_paragraph()
    header.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name_run = header.add_run(resume.full_name)
    name_run.font.size = Pt(16)
    name_run.font.bold = True
    
    # Contact Info
    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact_info = [resume.location, resume.phone, resume.email]
    if resume.linkedin:
        contact_info.append(f"LinkedIn: {resume.linkedin}")
    if resume.github:
        contact_info.append(f"GitHub: {resume.github}")
    if resume.portfolio:
        contact_info.append(f"Portfolio: {resume.portfolio}")
    
    contact.add_run(" | ".join(contact_info))
    contact.space_after = Pt(12)
    
    # Professional Summary
    if resume.professional_summary:
        doc.add_heading("PROFESSIONAL SUMMARY", level=2)
        doc.add_paragraph(resume.professional_summary)
    
    # Technical Skills
    if resume.technical_skills:
        doc.add_heading("TECHNICAL SKILLS", level=2)
        skills_text = ", ".join(resume.technical_skills)
        doc.add_paragraph(skills_text)
    
    # Professional Experience
    if resume.professional_experience:
        doc.add_heading("PROFESSIONAL EXPERIENCE", level=2)
        for exp in resume.professional_experience:
            # Role and Company
            role_para = doc.add_paragraph()
            role_run = role_para.add_run(f"{exp.role} - {exp.company}")
            role_run.font.bold = True
            
            # Duration
            duration_para = doc.add_paragraph(exp.duration, style='List Bullet')
            duration_para.paragraph_format.left_indent = Inches(0)
            
            # Achievements
            for achievement in exp.description:
                doc.add_paragraph(achievement, style='List Bullet')
            
            doc.add_paragraph()  # Spacing
    
    # Projects
    if resume.projects:
        doc.add_heading("PROJECTS", level=2)
        for project in resume.projects:
            # Project Title and Technologies
            proj_para = doc.add_paragraph()
            proj_run = proj_para.add_run(f"{project.title}")
            proj_run.font.bold = True
            if project.technologies:
                proj_para.add_run(f" | {', '.join(project.technologies)}")
            
            # URLs
            if project.github_url or project.live_url:
                url_para = doc.add_paragraph()
                urls = []
                if project.github_url:
                    urls.append(f"GitHub: {project.github_url}")
                if project.live_url:
                    urls.append(f"Live: {project.live_url}")
                url_para.add_run(" | ".join(urls))
            
            # Description
            for desc in project.description:
                doc.add_paragraph(desc, style='List Bullet')
            
            doc.add_paragraph()  # Spacing
    
    # Certifications
    if resume.certifications:
        doc.add_heading("CERTIFICATIONS", level=2)
        for cert in resume.certifications:
            cert_text = f"{cert.name} - {cert.issuer}"
            if cert.year:
                cert_text += f" ({cert.year})"
            doc.add_paragraph(cert_text, style='List Bullet')
    
    doc.save(output_path)
    return output_path
