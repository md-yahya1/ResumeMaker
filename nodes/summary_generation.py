from models.state import WorkflowState


def generate_summary(
    state: WorkflowState,
    summary_chain,
) -> WorkflowState:
    """
    Generate a professional summary tailored to the target role and update workflow state.
    """
    state.professional_summary = summary_chain.invoke(
        {
            "candidate_profile": state.candidate.model_dump_json(indent=2),
            "candidate_analysis": state.candidate_analysis.model_dump_json(indent=2)
            if state.candidate_analysis is not None
            else "",
            "jd_analysis": state.jd_analysis.model_dump_json(indent=2)
            if state.jd_analysis is not None
            else "",
        }
    ).professional_summary

    return state
