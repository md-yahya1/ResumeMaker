"""Render workflow results and export download buttons."""

import json
import re
from pathlib import Path

import streamlit as st

from exporters.resume_exporter import ResumeExporter
from models.state import WorkflowState


def _slugify(text: str) -> str:
    slug = re.sub(r"[^\w\s-]", "", text.lower())
    slug = re.sub(r"[-\s]+", "_", slug).strip("_")
    return slug or "resume"


def render_optional_warnings(warnings: list[str]) -> None:
    if not warnings:
        return
    st.markdown("##### Optional section notices")
    for warning in warnings:
        st.warning(warning, icon="⚠️")


def render_results(result: WorkflowState) -> None:
    st.markdown("---")
    st.subheader("Generated Results")

    with st.expander("JD Analysis", expanded=True):
        if result.jd_analysis:
            st.json(result.jd_analysis.model_dump())
        else:
            st.info("No JD analysis available.")

    with st.expander("Candidate Analysis"):
        if result.candidate_analysis:
            st.json(result.candidate_analysis.model_dump())
        else:
            st.info("No candidate analysis available.")

    with st.expander("Professional Summary"):
        if result.professional_summary:
            st.markdown(result.professional_summary)
        else:
            st.info("No professional summary generated.")

    with st.expander("Optimized Skills"):
        if result.optimized_skills:
            st.write(", ".join(result.optimized_skills))
        else:
            st.info("No optimized skills.")

    with st.expander("Enhanced Experience"):
        if result.enhanced_experience:
            for exp in result.enhanced_experience:
                st.markdown(f"**{exp.role}** — {exp.company} ({exp.duration})")
                for bullet in exp.description:
                    st.markdown(f"- {bullet}")
        else:
            st.info("No enhanced experience.")

    with st.expander("Selected Projects"):
        if result.selected_projects:
            for project in result.selected_projects:
                st.markdown(f"**{project.title}**")
                if project.technologies:
                    st.caption("Technologies: " + ", ".join(project.technologies))
                for bullet in project.description:
                    st.markdown(f"- {bullet}")
                if project.github_url:
                    st.markdown(f"[GitHub]({project.github_url})")
        else:
            st.info("No selected projects.")

    with st.expander("Prioritized Certifications"):
        if result.prioritized_certifications:
            for cert in result.prioritized_certifications:
                year = f" ({cert.year})" if cert.year else ""
                st.markdown(f"- **{cert.name}** — {cert.issuer}{year}")
        else:
            st.info("No prioritized certifications.")

    with st.expander("Final Resume", expanded=True):
        if result.resume:
            st.json(result.resume.model_dump())
        else:
            st.info("No final resume assembled.")

    if result.resume:
        render_download_buttons(result)


def render_download_buttons(result: WorkflowState) -> None:
    st.markdown("##### Download Resume")
    if not result.resume:
        return

    prefix = _slugify(result.resume.full_name)
    exporter = ResumeExporter(output_dir="output")

    col_pdf, col_docx, col_json = st.columns(3)

    try:
        pdf_path = exporter.export_pdf(result.resume, prefix)
        with col_pdf:
            st.download_button(
                label="Download PDF",
                data=Path(pdf_path).read_bytes(),
                file_name=f"{prefix}.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
    except Exception as exc:
        with col_pdf:
            st.error(f"PDF export failed: {exc}")

    try:
        docx_path = exporter.export_docx(result.resume, prefix)
        with col_docx:
            st.download_button(
                label="Download DOCX",
                data=Path(docx_path).read_bytes(),
                file_name=f"{prefix}.docx",
                mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                use_container_width=True,
            )
    except Exception as exc:
        with col_docx:
            st.error(f"DOCX export failed: {exc}")

    try:
        json_path = exporter.export_json(result.resume, prefix)
        with col_json:
            st.download_button(
                label="Download JSON",
                data=json.dumps(
                    json.loads(Path(json_path).read_text(encoding="utf-8")),
                    indent=2,
                ).encode("utf-8"),
                file_name=f"{prefix}.json",
                mime="application/json",
                use_container_width=True,
            )
    except Exception as exc:
        with col_json:
            st.error(f"JSON export failed: {exc}")
