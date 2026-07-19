"""Results view and download actions."""

from pathlib import Path

import streamlit as st

from ui.app_state import Step, go_to, reset_wizard
from ui.display import render_download_buttons, render_optional_warnings


def render_results_panel() -> None:
    if st.session_state.last_warnings:
        render_optional_warnings(st.session_state.last_warnings)

    result = st.session_state.workflow_result
    if result is None or result.resume is None:
        st.warning("No results yet.")
        if st.button("Go back", use_container_width=True):
            go_to(Step.JOB)
        return

    st.success("Resume generated successfully.")

    st.markdown("#### Professional Summary")
    if result.professional_summary:
        st.markdown(result.professional_summary)
    else:
        st.info("No summary generated.")

    st.markdown("#### Final Resume")
    st.json(result.resume.model_dump())

    exports = st.session_state.get("export_paths") or {}
    if exports:
        st.markdown("#### Exported Files")
        for fmt, path in exports.items():
            if isinstance(path, str) and path.startswith("Error"):
                st.error(f"{fmt.upper()}: {path}")
            else:
                st.markdown(f"- **{fmt.upper()}:** `{Path(path).resolve()}`")

    render_download_buttons(result)

    st.markdown("---")
    nav1, nav2 = st.columns(2)
    with nav1:
        if st.button("Edit and regenerate", use_container_width=True):
            go_to(Step.REVIEW)
    with nav2:
        if st.button("Start over", use_container_width=True):
            reset_wizard()
