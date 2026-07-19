"""
Streamlit interface for Resume Maker.

Run with: streamlit run streamlit_app.py
"""

import streamlit as st

from ui.app_state import Step, active_steps, init_session_state
from ui.components.jd_panel import render_jd_panel
from ui.components.landing import render_landing
from ui.components.profile_form import render_profile_form
from ui.components.results_panel import render_results_panel
from ui.components.upload_panel import render_upload_panel
from ui.styles import inject_styles, render_page_header, render_step_indicator
from utils.docx_import import DOCX_INSTALL_HINT, docx_available
from utils.reportlab_import import reportlab_available


STEP_TITLES = {
    Step.LANDING: ("Resume Maker", "Tailor your resume to any job description."),
    Step.UPLOAD: ("Upload Resume", "We'll extract your details for review."),
    Step.REVIEW: ("Your Profile", "Confirm or edit your information."),
    Step.JOB: ("Target Job", "Add the job description you're applying for."),
    Step.RESULTS: ("Your Resume", "Review results and download exports."),
}


def _render_sidebar() -> None:
    st.markdown("### Guide")
    st.markdown(
        """
        1. Choose upload or manual entry
        2. Review your profile
        3. Paste the job description
        4. Download JSON, DOCX, or PDF
        """
    )
    st.markdown("---")
    st.markdown("**Required:** name, email, skills, education, job description")
    st.markdown("---")
    if not docx_available():
        st.warning(DOCX_INSTALL_HINT)
    if not reportlab_available():
        st.warning("PDF export unavailable. Run: pip install reportlab")
    st.caption("Requires `HUGGINGFACEHUB_API_TOKEN` and `MODEL_ID` in `.env`.")


def main() -> None:
    st.set_page_config(page_title="Resume Maker", page_icon="📄", layout="wide")
    inject_styles()
    init_session_state()

    step: Step = st.session_state.current_step
    steps = active_steps() if st.session_state.input_mode else [Step.LANDING]

    title, subtitle = STEP_TITLES.get(step, STEP_TITLES[Step.LANDING])
    render_page_header(title, subtitle)

    if st.session_state.input_mode and step != Step.LANDING:
        render_step_indicator(step, steps)

    if step == Step.LANDING:
        render_landing()
    elif step == Step.UPLOAD:
        render_upload_panel()
    elif step == Step.REVIEW:
        render_profile_form()
    elif step == Step.JOB:
        render_jd_panel()
    elif step == Step.RESULTS:
        render_results_panel()

    with st.sidebar:
        _render_sidebar()


if __name__ == "__main__":
    main()
