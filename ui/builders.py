"""Construct Pydantic models from raw UI input."""

from pydantic import ValidationError

from models.candidate import Candidate, Certification, Education, Project
from models.jd import JobDescription
from models.state import WorkflowState


def parse_comma_separated(value: str) -> list[str]:
    if not value or not value.strip():
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def parse_bullet_points(value: str) -> list[str]:
    if not value or not value.strip():
        return []
    lines: list[str] = []
    for line in value.strip().splitlines():
        cleaned = line.strip()
        if cleaned.startswith("- "):
            cleaned = cleaned[2:].strip()
        elif cleaned.startswith("• "):
            cleaned = cleaned[2:].strip()
        if cleaned:
            lines.append(cleaned)
    return lines


def safe_int(value: str | int | float | None) -> int | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    try:
        return int(float(text))
    except (ValueError, TypeError):
        return None


def safe_float(value: str | int | float | None) -> float | None:
    if value is None:
        return None
    text = str(value).strip()
    if not text:
        return None
    try:
        return float(text)
    except (ValueError, TypeError):
        return None


def _has_valid_education(entries: list[dict]) -> bool:
    for entry in entries:
        degree = (entry.get("degree") or "").strip()
        institution = (entry.get("institution") or "").strip()
        if degree and institution:
            return True
    return False


def build_education(entries: list[dict]) -> list[Education]:
    result: list[Education] = []
    for entry in entries:
        result.append(
            Education(
                degree=(entry.get("degree") or "").strip(),
                institution=(entry.get("institution") or "").strip(),
                graduation_year=safe_int(entry.get("graduation_year")),
                cgpa=safe_float(entry.get("cgpa")),
            )
        )
    return result


def build_projects(entries: list[dict]) -> list[Project]:
    result: list[Project] = []
    for entry in entries:
        github_url = (entry.get("github_url") or "").strip()
        result.append(
            Project(
                title=(entry.get("title") or "").strip(),
                technologies=parse_comma_separated(entry.get("technologies") or ""),
                description=parse_bullet_points(entry.get("description") or ""),
                github_url=github_url if github_url else None,
            )
        )
    return result


def build_certifications(entries: list[dict]) -> list[Certification]:
    result: list[Certification] = []
    for entry in entries:
        result.append(
            Certification(
                name=(entry.get("name") or "").strip(),
                issuer=(entry.get("issuer") or "").strip(),
                year=safe_int(entry.get("year")),
            )
        )
    return result


def build_candidate(
    *,
    full_name: str,
    email: str,
    phone: str,
    location: str,
    current_role: str,
    years_of_experience: str,
    education_entries: list[dict],
    skills_text: str,
    project_entries: list[dict],
    certification_entries: list[dict],
) -> tuple[Candidate | None, str | None]:
    """
    Build a Candidate model from UI fields.

    Returns (candidate, error_message). error_message is set only when
    mandatory fields are missing or Pydantic rejects the payload.
    """
    name = full_name.strip()
    if not name:
        return None, "Full Name is required."

    email_value = email.strip()
    if not email_value:
        return None, "Email is required."

    skills = parse_comma_separated(skills_text)
    if not skills:
        return None, "At least one skill is required."

    if not _has_valid_education(education_entries):
        return None, "At least one education entry with Degree and Institution is required."

    years = safe_float(years_of_experience)
    if years is None:
        years = 0.0

    try:
        candidate = Candidate(
            full_name=name,
            email=email_value,
            phone=(phone or "").strip(),
            location=(location or "").strip(),
            current_role=(current_role or "").strip(),
            years_of_experience=years,
            education=build_education(education_entries),
            skills=skills,
            projects=build_projects(project_entries),
            certifications=build_certifications(certification_entries),
        )
    except ValidationError as exc:
        return None, str(exc)

    return candidate, None


def build_job_description(content: str) -> tuple[JobDescription | None, str | None]:
    text = (content or "").strip()
    if not text:
        return None, "Job Description is required."
    return JobDescription(content=text), None


def build_workflow_state(
    candidate: Candidate,
    job_description: JobDescription,
) -> WorkflowState:
    return WorkflowState(
        candidate=candidate,
        job_description=job_description,
    )
