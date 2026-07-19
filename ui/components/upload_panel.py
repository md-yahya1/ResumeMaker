"""Resume file upload and parse-to-form."""

import streamlit as st

from ui.app_state import Step, go_to
from ui.file_extractors import extract_text_from_bytes, get_supported_extensions
from ui.form_state import apply_resume_to_form
from ui.resume_text_parser import parse_resume_text
from utils.docx_import import DOCX_INSTALL_HINT, docx_available


def _upload_types() -> list[str]:
    types = ["pdf", "txt"]
    if docx_available():
        types.insert(1, "docx")
    return types


def render_upload_panel() -> None:
    supported = ", ".join(ext.upper().lstrip(".") for ext in sorted(get_supported_extensions()))
    st.caption(f"Supported formats: {supported}")

    if not docx_available():
        st.info(DOCX_INSTALL_HINT)

    resume_file = st.file_uploader(
        "Upload your resume",
        type=_upload_types(),
        key="resume_file_uploader",
    )

    if resume_file is not None:
        try:
            st.session_state.resume_upload_text = extract_text_from_bytes(
                resume_file.getvalue(),
                resume_file.name,
            )
        except Exception as exc:
            st.error(f"Could not read resume file: {exc}")
            st.session_state.resume_upload_text = ""

    if st.session_state.resume_upload_text:
        with st.expander("Preview extracted text"):
            st.text(st.session_state.resume_upload_text[:4000])

        st.info("Parsing is best-effort. You'll review and fix fields on the next step.")

        if st.button("Parse and continue", type="primary", use_container_width=True):
            try:
                parsed = parse_resume_text(st.session_state.resume_upload_text)
                apply_resume_to_form(parsed)
                go_to(Step.REVIEW)
            except Exception as exc:
                st.error(f"Could not parse resume: {exc}")

    nav1, nav2 = st.columns(2)
    with nav1:
        if st.button("Back", use_container_width=True):
            go_to(Step.LANDING)
    with nav2:
        if st.button("Skip to manual form", use_container_width=True):
            go_to(Step.REVIEW)
