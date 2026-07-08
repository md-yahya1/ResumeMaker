from models.state import WorkflowState


def organize_certifications(
    state: WorkflowState,
    certifications_chain,
) -> WorkflowState:
    """
    Organize and prioritize certifications by relevance to the target role and update workflow state.
    """
    state.prioritized_certifications = certifications_chain.invoke(
        {
            "candidate_profile": state.candidate.model_dump_json(indent=2),
            "candidate_analysis": state.candidate_analysis.model_dump_json(indent=2)
            if state.candidate_analysis is not None
            else "",
            "jd_analysis": state.jd_analysis.model_dump_json(indent=2)
            if state.jd_analysis is not None
            else "",
        }
    ).prioritized_certifications

    return state
