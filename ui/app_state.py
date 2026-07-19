"""Session state defaults and wizard step helpers."""

from enum import Enum

import streamlit as st


class Step(str, Enum):
    LANDING = "landing"
    UPLOAD = "upload"
    REVIEW = "review"
    JOB = "job"
    RESULTS = "results"


STEP_LABELS = {
    Step.LANDING: "Start",
    Step.UPLOAD: "Upload",
    Step.REVIEW: "Review",
    Step.JOB: "Job",
    Step.RESULTS: "Generate",
}


def init_session_state() -> None:
    defaults = {
        "current_step": Step.LANDING,
        "input_mode": None,
        "education_count": 1,
        "project_count": 1,
        "certification_count": 1,
        "workflow_result": None,
        "last_warnings": [],
        "resume_upload_text": "",
        "form_error": None,
        "profile_snapshot": None,
        "export_paths": None,
        "saved_job_description": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def go_to(step: Step, *, keep_error: bool = False) -> None:
    st.session_state.current_step = step
    if not keep_error:
        st.session_state.form_error = None
    st.rerun()


def reset_wizard() -> None:
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    init_session_state()
    st.rerun()


def active_steps() -> list[Step]:
    if st.session_state.input_mode == "upload":
        return [Step.LANDING, Step.UPLOAD, Step.REVIEW, Step.JOB, Step.RESULTS]
    return [Step.LANDING, Step.REVIEW, Step.JOB, Step.RESULTS]
