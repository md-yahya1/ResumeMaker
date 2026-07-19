"""Job description input and workflow trigger."""

import re

import streamlit as st

from exporters.resume_exporter import ResumeExporter
from ui.app_state import Step, go_to
from ui.builders import build_candidate, build_job_description, build_workflow_state
from ui.components.profile_form import collect_form_data
from ui.display import render_optional_warnings
from ui.file_extractors import extract_text_from_bytes
from ui.form_state import apply_job_description_to_form
from ui.validators import collect_optional_warnings
from utils.docx_import import docx_available


def _upload_types() -> list[str]:
    types = ["pdf", "txt"]
    if docx_available():
        types.insert(1, "docx")
    return types


def _slugify(text: str) -> str:
    slug = re.sub(r"[^\w\s-]", "", text.lower())
    slug = re.sub(r"[-\s]+", "_", slug).strip("_")
    return slug or "resume"


def _run_workflow(job_description_text: str) -> None:
    # Always persist the JD text first so it survives any rerun
    st.session_state.saved_job_description = job_description_text

    # Guard: profile must have been saved before reaching this step
    if not st.session_state.get("profile_snapshot"):
        st.error(
            "⚠️ Your profile data was not saved. "
            "Please click **Back to profile**, review your information, and try again."
        )
        return

    form = collect_form_data()

    candidate, candidate_error = build_candidate(
        full_name=form["full_name"],
        email=form["email"],
        phone=form["phone"],
        location=form["location"],
        current_role=form["current_role"],
        years_of_experience=form["years_of_experience"],
        education_entries=form["education_entries"],
        skills_text=form["skills_text"],
        project_entries=form["project_entries"],
        certification_entries=form["certification_entries"],
    )
    if candidate_error:
        st.error(
            f"⚠️ Profile incomplete: {candidate_error} "
            "Please click **Back to profile** to fix this."
        )
        return

    job_description, jd_error = build_job_description(job_description_text)
    if jd_error:
        st.error(jd_error)
        return

    warnings = collect_optional_warnings(
        phone=form["phone"],
        location=form["location"],
        current_role=form["current_role"],
        project_entries=form["project_entries"],
        certification_entries=form["certification_entries"],
    )
    st.session_state.last_warnings = warnings
    render_optional_warnings(warnings)

    state = build_workflow_state(candidate, job_description)

    with st.spinner("Generating your tailored resume… This may take a minute."):
        try:
            from workflow import ResumeWorkflow

            result = ResumeWorkflow().invoke(state)
            st.session_state.workflow_result = result

            if result.resume:
                prefix = _slugify(result.resume.full_name)
                exporter = ResumeExporter(output_dir="output")
                st.session_state.export_paths = exporter.export_all(result.resume, prefix)

            go_to(Step.RESULTS)
        except Exception as exc:
            # LLM unavailable — fall back to direct assembly from candidate data
            st.warning(
                "⚠️ AI tailoring was unavailable (LLM error). "
                "Generating resume directly from your profile data instead."
            )
            try:
                from nodes.fallback_assembly import assemble_resume_fallback

                result = assemble_resume_fallback(state)
                st.session_state.workflow_result = result

                if result.resume:
                    prefix = _slugify(result.resume.full_name)
                    exporter = ResumeExporter(output_dir="output")
                    st.session_state.export_paths = exporter.export_all(result.resume, prefix)

                go_to(Step.RESULTS)
            except Exception as fallback_exc:
                st.error("Resume generation failed completely.")
                st.exception(fallback_exc)
                st.session_state.workflow_result = None
                st.session_state.export_paths = None


def render_jd_panel() -> None:
    st.markdown("#### Job Description *")
    st.caption("Paste the full job description or upload a file.")

    # Restore saved JD text so it persists across reruns (e.g. after file upload)
    saved_jd = st.session_state.get("saved_job_description", "")
    if saved_jd and not st.session_state.get("job_description_text"):
        st.session_state.job_description_text = saved_jd

    jd_file = st.file_uploader("Upload job description (optional)", type=_upload_types(), key="jd_file_uploader")
    if jd_file is not None:
        try:
            text = extract_text_from_bytes(jd_file.getvalue(), jd_file.name)
            apply_job_description_to_form(text)
            st.session_state.saved_job_description = text
            st.success("Job description loaded from file.")
        except Exception as exc:
            st.error(f"Could not read file: {exc}")

    job_description_text = st.text_area(
        "Job description",
        placeholder="Paste the complete job description here…",
        key="job_description_text",
        height=240,
        label_visibility="collapsed",
    )

    nav1, nav2 = st.columns(2)
    with nav1:
        if st.button("Back to profile", use_container_width=True):
            go_to(Step.REVIEW)
    with nav2:
        if st.button("Generate resume", type="primary", use_container_width=True):
            _run_workflow(job_description_text)
