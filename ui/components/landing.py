"""Landing page — choose upload or manual entry."""

import streamlit as st

from ui.app_state import Step, go_to


def render_landing() -> None:
    st.markdown("### How would you like to start?")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            **I have a resume**

            Upload PDF, DOCX, or TXT. We'll extract your details so you can review and edit them.
            """
        )
        if st.button("Upload resume", type="primary", use_container_width=True, key="btn_upload"):
            st.session_state.input_mode = "upload"
            go_to(Step.UPLOAD)

    with col2:
        st.markdown(
            """
            **Start from scratch**

            Enter your name, skills, education, and other details manually.
            """
        )
        if st.button("Enter manually", use_container_width=True, key="btn_manual"):
            st.session_state.input_mode = "manual"
            go_to(Step.REVIEW)
