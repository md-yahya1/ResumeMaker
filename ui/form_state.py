"""Apply parsed upload data and persist profile snapshots across wizard steps."""

import streamlit as st


def save_profile_snapshot(data: dict) -> None:
    """Persist profile form data so it survives step navigation."""
    st.session_state.profile_snapshot = data
    st.session_state.education_count = max(len(data.get("education_entries") or []), 1)
    st.session_state.project_count = max(len(data.get("project_entries") or []), 1)
    st.session_state.certification_count = max(len(data.get("certification_entries") or []), 1)


def hydrate_profile_widgets() -> None:
    """Push saved snapshot into widget session-state keys before rendering."""
    snap = st.session_state.get("profile_snapshot")
    if not snap:
        return

    st.session_state.full_name = snap.get("full_name", "")
    st.session_state.email = snap.get("email", "")
    st.session_state.phone = snap.get("phone", "")
    st.session_state.location = snap.get("location", "")
    st.session_state.current_role = snap.get("current_role", "")
    st.session_state.years_of_experience = snap.get("years_of_experience", "")
    st.session_state.skills_text = snap.get("skills_text", "")

    for i, entry in enumerate(snap.get("education_entries") or []):
        st.session_state[f"edu_degree_{i}"] = entry.get("degree", "")
        st.session_state[f"edu_institution_{i}"] = entry.get("institution", "")
        st.session_state[f"edu_year_{i}"] = entry.get("graduation_year", "")
        st.session_state[f"edu_cgpa_{i}"] = entry.get("cgpa", "")

    for i, entry in enumerate(snap.get("project_entries") or []):
        st.session_state[f"proj_title_{i}"] = entry.get("title", "")
        st.session_state[f"proj_tech_{i}"] = entry.get("technologies", "")
        st.session_state[f"proj_desc_{i}"] = entry.get("description", "")
        st.session_state[f"proj_github_{i}"] = entry.get("github_url", "")

    for i, entry in enumerate(snap.get("certification_entries") or []):
        st.session_state[f"cert_name_{i}"] = entry.get("name", "")
        st.session_state[f"cert_issuer_{i}"] = entry.get("issuer", "")
        st.session_state[f"cert_year_{i}"] = entry.get("year", "")


def snapshot_from_parsed(parsed: dict) -> dict:
    return {
        "full_name": parsed.get("full_name", ""),
        "email": parsed.get("email", ""),
        "phone": parsed.get("phone", ""),
        "location": parsed.get("location", ""),
        "current_role": parsed.get("current_role", ""),
        "years_of_experience": parsed.get("years_of_experience", ""),
        "skills_text": parsed.get("skills_text", ""),
        "education_entries": parsed.get("education_entries") or [{}],
        "project_entries": parsed.get("project_entries") or [],
        "certification_entries": parsed.get("certification_entries") or [],
    }


def apply_resume_to_form(parsed: dict) -> None:
    """Populate widget session-state keys from parsed resume data."""
    save_profile_snapshot(snapshot_from_parsed(parsed))
    hydrate_profile_widgets()


def apply_job_description_to_form(text: str) -> None:
    st.session_state.job_description_text = text
