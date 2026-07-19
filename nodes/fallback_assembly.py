"""
Fallback resume assembly — no LLM required.

Used when the HuggingFace endpoint is unavailable or returns an error.
Produces a well-structured resume directly from the candidate's raw input.
"""

from models.candidate import Experience
from models.resume import Resume
from models.state import WorkflowState


def _basic_summary(candidate) -> str:
    """Generate a simple summary without an LLM."""
    role = candidate.current_role or "professional"
    yoe = int(candidate.years_of_experience) if candidate.years_of_experience else None
    skills_preview = ", ".join(candidate.skills[:5]) if candidate.skills else ""

    parts = [f"{candidate.full_name} is a {role}"]
    if yoe:
        parts.append(f"with {yoe}+ year{'s' if yoe != 1 else ''} of experience")
    if skills_preview:
        parts.append(f"skilled in {skills_preview}")
    return " ".join(parts) + "."


def _fallback_experience(candidate) -> list[Experience]:
    """Return existing experience or an empty list."""
    return candidate.experience or []


def assemble_resume_fallback(state: WorkflowState) -> WorkflowState:
    """
    Build a resume directly from candidate data, bypassing all LLM nodes.
    Skills, projects, and certifications are passed through as-is.
    A basic professional summary is generated from profile fields.
    """
    c = state.candidate

    resume = Resume(
        full_name=c.full_name,
        email=c.email,
        phone=c.phone,
        location=c.location,
        linkedin=c.linkedin,
        github=c.github,
        portfolio=c.portfolio,
        professional_summary=(
            state.professional_summary
            if state.professional_summary
            else _basic_summary(c)
        ),
        technical_skills=state.optimized_skills if state.optimized_skills else c.skills,
        professional_experience=(
            state.enhanced_experience
            if state.enhanced_experience
            else _fallback_experience(c)
        ),
        projects=state.selected_projects if state.selected_projects else c.projects,
        certifications=(
            state.prioritized_certifications
            if state.prioritized_certifications
            else c.certifications
        ),
    )

    state.resume = resume
    return state
