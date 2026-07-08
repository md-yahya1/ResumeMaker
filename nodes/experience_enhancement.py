from models.state import WorkflowState


def enhance_experience(
    state: WorkflowState,
    experience_chain,
) -> WorkflowState:
    """
    Tailor the candidate's experience entries for the target role and update workflow state.
    """
    state.enhanced_experience = experience_chain.invoke(
        {
            "candidate_profile": state.candidate.model_dump_json(indent=2),
            "candidate_analysis": state.candidate_analysis.model_dump_json(indent=2)
            if state.candidate_analysis is not None
            else "",
            "jd_analysis": state.jd_analysis.model_dump_json(indent=2)
            if state.jd_analysis is not None
            else "",
            "optimized_skills": ", ".join(state.optimized_skills),
        }
    ).enhanced_experience

    return state
