from models.state import WorkflowState
from models.resume import Resume


def assemble_resume(state: WorkflowState) -> WorkflowState:
    """
    Assemble all optimized components into the final Resume object.
    Combines candidate profile with all enhanced resume sections.
    """
    resume = Resume(
        # Profile Information
        full_name=state.candidate.full_name,
        email=state.candidate.email,
        phone=state.candidate.phone,
        location=state.candidate.location,
        linkedin=state.candidate.linkedin,
        github=state.candidate.github,
        portfolio=state.candidate.portfolio,
        # Generated Sections
        professional_summary=state.professional_summary,
        technical_skills=state.optimized_skills,
        professional_experience=state.enhanced_experience,
        projects=state.selected_projects,
        certifications=state.prioritized_certifications,
    )

    state.resume = resume
    return state
