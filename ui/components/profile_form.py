"""Shared candidate profile form (manual entry + upload review)."""

import streamlit as st

from ui.app_state import Step, go_to
from ui.builders import build_candidate
from ui.form_state import hydrate_profile_widgets, save_profile_snapshot


def _render_personal() -> dict:
    st.markdown("#### Personal")
    col1, col2 = st.columns(2)
    with col1:
        full_name = st.text_input("Full Name *", placeholder="Jane Doe", key="full_name")
        email = st.text_input("Email *", placeholder="jane@example.com", key="email")
        phone = st.text_input("Phone", placeholder="+1 555-000-0000", key="phone")
    with col2:
        location = st.text_input("Location", placeholder="City, Country", key="location")
        current_role = st.text_input("Current Role", placeholder="Software Engineer", key="current_role")
        years_of_experience = st.text_input("Years of Experience", placeholder="3", key="years_of_experience")
    return {
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "location": location,
        "current_role": current_role,
        "years_of_experience": years_of_experience,
    }


def _render_education() -> list[dict]:
    st.markdown("#### Education *")
    st.caption("At least one entry with Degree and Institution.")

    if st.button("Add education", key="add_edu"):
        st.session_state.education_count += 1
        st.rerun()

    entries: list[dict] = []
    for i in range(st.session_state.education_count):
        with st.expander(f"Education #{i + 1}", expanded=(i == 0)):
            c1, c2 = st.columns(2)
            with c1:
                degree = st.text_input("Degree *" if i == 0 else "Degree", key=f"edu_degree_{i}")
                institution = st.text_input(
                    "Institution *" if i == 0 else "Institution", key=f"edu_institution_{i}"
                )
            with c2:
                graduation_year = st.text_input("Graduation Year", key=f"edu_year_{i}")
                cgpa = st.text_input("CGPA", key=f"edu_cgpa_{i}")
            entries.append(
                {
                    "degree": degree,
                    "institution": institution,
                    "graduation_year": graduation_year,
                    "cgpa": cgpa,
                }
            )
    return entries


def _render_skills() -> str:
    st.markdown("#### Skills *")
    return st.text_area(
        "Comma-separated skills",
        placeholder="Python, SQL, FastAPI, Docker",
        key="skills_text",
        height=80,
        label_visibility="collapsed",
    )


def _render_projects() -> list[dict]:
    st.markdown("#### Projects")
    if st.button("Add project", key="add_proj"):
        st.session_state.project_count += 1
        st.rerun()

    entries: list[dict] = []
    for i in range(st.session_state.project_count):
        with st.expander(f"Project #{i + 1}", expanded=False):
            title = st.text_input("Title", key=f"proj_title_{i}")
            technologies = st.text_input("Technologies", key=f"proj_tech_{i}")
            description = st.text_area("Description (one bullet per line)", key=f"proj_desc_{i}", height=100)
            github_url = st.text_input("GitHub URL", key=f"proj_github_{i}")
            entries.append(
                {
                    "title": title,
                    "technologies": technologies,
                    "description": description,
                    "github_url": github_url,
                }
            )
    return entries


def _render_certifications() -> list[dict]:
    st.markdown("#### Certifications")
    if st.button("Add certification", key="add_cert"):
        st.session_state.certification_count += 1
        st.rerun()

    entries: list[dict] = []
    for i in range(st.session_state.certification_count):
        with st.expander(f"Certification #{i + 1}", expanded=False):
            c1, c2, c3 = st.columns(3)
            with c1:
                name = st.text_input("Name", key=f"cert_name_{i}")
            with c2:
                issuer = st.text_input("Issuer", key=f"cert_issuer_{i}")
            with c3:
                year = st.text_input("Year", key=f"cert_year_{i}")
            entries.append({"name": name, "issuer": issuer, "year": year})
    return entries


def collect_form_data() -> dict:
    """Read profile data from snapshot or widget session-state keys."""
    snap = st.session_state.get("profile_snapshot")
    if snap:
        return snap

    education_entries = []
    for i in range(st.session_state.education_count):
        education_entries.append(
            {
                "degree": st.session_state.get(f"edu_degree_{i}", ""),
                "institution": st.session_state.get(f"edu_institution_{i}", ""),
                "graduation_year": st.session_state.get(f"edu_year_{i}", ""),
                "cgpa": st.session_state.get(f"edu_cgpa_{i}", ""),
            }
        )

    project_entries = []
    for i in range(st.session_state.project_count):
        project_entries.append(
            {
                "title": st.session_state.get(f"proj_title_{i}", ""),
                "technologies": st.session_state.get(f"proj_tech_{i}", ""),
                "description": st.session_state.get(f"proj_desc_{i}", ""),
                "github_url": st.session_state.get(f"proj_github_{i}", ""),
            }
        )

    certification_entries = []
    for i in range(st.session_state.certification_count):
        certification_entries.append(
            {
                "name": st.session_state.get(f"cert_name_{i}", ""),
                "issuer": st.session_state.get(f"cert_issuer_{i}", ""),
                "year": st.session_state.get(f"cert_year_{i}", ""),
            }
        )

    return {
        "full_name": st.session_state.get("full_name", ""),
        "email": st.session_state.get("email", ""),
        "phone": st.session_state.get("phone", ""),
        "location": st.session_state.get("location", ""),
        "current_role": st.session_state.get("current_role", ""),
        "years_of_experience": st.session_state.get("years_of_experience", ""),
        "skills_text": st.session_state.get("skills_text", ""),
        "education_entries": education_entries,
        "project_entries": project_entries,
        "certification_entries": certification_entries,
    }


def render_profile_form() -> None:
    hydrate_profile_widgets()

    if st.session_state.input_mode == "upload":
        st.info("Review the parsed fields below. Fix anything that looks wrong before continuing.")

    personal = _render_personal()
    education_entries = _render_education()
    skills_text = _render_skills()
    project_entries = _render_projects()
    certification_entries = _render_certifications()

    if st.session_state.form_error:
        st.error(st.session_state.form_error)

    nav1, nav2 = st.columns(2)
    with nav1:
        back_step = Step.UPLOAD if st.session_state.input_mode == "upload" else Step.LANDING
        if st.button("Back", use_container_width=True):
            go_to(back_step)
    with nav2:
        if st.button("Continue to job description", type="primary", use_container_width=True):
            form_data = {
                "full_name": personal["full_name"],
                "email": personal["email"],
                "phone": personal["phone"],
                "location": personal["location"],
                "current_role": personal["current_role"],
                "years_of_experience": personal["years_of_experience"],
                "skills_text": skills_text,
                "education_entries": education_entries,
                "project_entries": project_entries,
                "certification_entries": certification_entries,
            }
            _, error = build_candidate(
                full_name=form_data["full_name"],
                email=form_data["email"],
                phone=form_data["phone"],
                location=form_data["location"],
                current_role=form_data["current_role"],
                years_of_experience=form_data["years_of_experience"],
                education_entries=form_data["education_entries"],
                skills_text=form_data["skills_text"],
                project_entries=form_data["project_entries"],
                certification_entries=form_data["certification_entries"],
            )
            if error:
                st.session_state.form_error = error
                st.rerun()
            save_profile_snapshot(form_data)
            go_to(Step.JOB)
