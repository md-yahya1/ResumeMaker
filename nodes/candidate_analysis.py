from models.state import WorkflowState


def analyze_candidate(
    state: WorkflowState,
    candidate_chain,
) -> WorkflowState:
    """
    Analyze the candidate profile against the job analysis and update workflow state.
    """
    state.candidate_analysis = candidate_chain.invoke(
        {
            "candidate_profile": state.candidate.model_dump_json(indent=2),
            "jd_analysis": state.jd_analysis.model_dump_json(indent=2)
            if state.jd_analysis is not None
            else "",
        }
    )

    return state