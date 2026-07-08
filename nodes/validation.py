from models.state import WorkflowState

def validate_input(state: WorkflowState) -> WorkflowState:
    """
    Validate the workflow input before executing any LLM calls.

    Raises:
        ValueError: If any required field is missing.
    """

    candidate = state.candidate
    job_description = state.job_description

    # ----------------------------
    # Candidate Validation
    # ----------------------------

    if not candidate.full_name.strip():
        raise ValueError("Candidate name is required.")

    if not candidate.email:
        raise ValueError("Candidate email is required.")

    if not candidate.skills:
        raise ValueError("Candidate must have at least one skill.")

    if not candidate.education:
        raise ValueError("Candidate education is required.")

    # ----------------------------
    # Job Description Validation
    # ----------------------------

    if not job_description.content.strip():
        raise ValueError("Job description cannot be empty.")

    return state