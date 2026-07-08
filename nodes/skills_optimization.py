from models.state import WorkflowState


def optimize_skills(
    state: WorkflowState,
    skills_chain,
) -> WorkflowState:
    """
    Optimize the candidate's skill list for the target role and update workflow state.
    """
    state.optimized_skills = skills_chain.invoke(
        {
            "candidate_profile": state.candidate.model_dump_json(indent=2),
            "candidate_analysis": state.candidate_analysis.model_dump_json(indent=2)
            if state.candidate_analysis is not None
            else "",
            "jd_analysis": state.jd_analysis.model_dump_json(indent=2)
            if state.jd_analysis is not None
            else "",
        }
    ).optimized_skills

    return state
