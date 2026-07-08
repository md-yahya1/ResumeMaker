from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

from models.resume import Resume


def export_resume_pdf(resume: Resume, output_path: str | Path) -> Path:
    """
    Export resume to PDF format.
    
    Args:
        resume: Resume object to export
        output_path: Path where PDF file will be saved
        
    Returns:
        Path to the generated PDF file
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=letter,
        rightMargin=0.5 * inch,
        leftMargin=0.5 * inch,
        topMargin=0.5 * inch,
        bottomMargin=0.5 * inch,
    )
    
    # Get styles and create custom styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#000000'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=11,
        textColor=colors.HexColor('#000000'),
        spaceAfter=6,
        spaceBefore=6,
        fontName='Helvetica-Bold',
        borderPadding=0,
    )
    
    contact_style = ParagraphStyle(
        'Contact',
        parent=styles['Normal'],
        fontSize=9,
        alignment=TA_CENTER,
        spaceAfter=12,
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=3,
        leading=12,
    )
    
    bullet_style = ParagraphStyle(
        'BulletStyle',
        parent=styles['Normal'],
        fontSize=9.5,
        leftIndent=20,
        bulletIndent=10,
        spaceAfter=2,
        leading=11,
    )
    
    story = []
    
    # Header - Name
    story.append(Paragraph(resume.full_name, title_style))
    
    # Contact Information
    contact_info = [resume.location, resume.phone, resume.email]
    if resume.linkedin:
        contact_info.append(f"LinkedIn: {resume.linkedin}")
    if resume.github:
        contact_info.append(f"GitHub: {resume.github}")
    if resume.portfolio:
        contact_info.append(f"Portfolio: {resume.portfolio}")
    
    story.append(Paragraph(" | ".join(contact_info), contact_style))
    story.append(Spacer(1, 0.1 * inch))
    
    # Professional Summary
    if resume.professional_summary:
        story.append(Paragraph("PROFESSIONAL SUMMARY", heading_style))
        story.append(Paragraph(resume.professional_summary, body_style))
        story.append(Spacer(1, 0.05 * inch))
    
    # Technical Skills
    if resume.technical_skills:
        story.append(Paragraph("TECHNICAL SKILLS", heading_style))
        skills_text = ", ".join(resume.technical_skills)
        story.append(Paragraph(skills_text, body_style))
        story.append(Spacer(1, 0.05 * inch))
    
    # Professional Experience
    if resume.professional_experience:
        story.append(Paragraph("PROFESSIONAL EXPERIENCE", heading_style))
        for exp in resume.professional_experience:
            # Role and Company
            role_text = f"<b>{exp.role}</b> - {exp.company} | {exp.duration}"
            story.append(Paragraph(role_text, body_style))
            
            # Achievements as bullets
            for achievement in exp.description:
                story.append(Paragraph(f"• {achievement}", bullet_style))
            
            story.append(Spacer(1, 0.04 * inch))
    
    # Projects
    if resume.projects:
        story.append(Paragraph("PROJECTS", heading_style))
        for project in resume.projects:
            # Project Title and Technologies
            proj_text = f"<b>{project.title}</b>"
            if project.technologies:
                proj_text += f" | {', '.join(project.technologies)}"
            story.append(Paragraph(proj_text, body_style))
            
            # URLs
            if project.github_url or project.live_url:
                urls = []
                if project.github_url:
                    urls.append(f"GitHub: {project.github_url}")
                if project.live_url:
                    urls.append(f"Live: {project.live_url}")
                story.append(Paragraph(" | ".join(urls), bullet_style))
            
            # Description
            for desc in project.description:
                story.append(Paragraph(f"• {desc}", bullet_style))
            
            story.append(Spacer(1, 0.04 * inch))
    
    # Certifications
    if resume.certifications:
        story.append(Paragraph("CERTIFICATIONS", heading_style))
        for cert in resume.certifications:
            cert_text = f"<b>{cert.name}</b> - {cert.issuer}"
            if cert.year:
                cert_text += f" ({cert.year})"
            story.append(Paragraph(f"• {cert_text}", bullet_style))
    
    # Build PDF
    doc.build(story)
    return output_path
