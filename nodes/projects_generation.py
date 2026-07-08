from models.state import WorkflowState


def generate_projects(
    state: WorkflowState,
    projects_chain,
) -> WorkflowState:
    """
    Select and optimize relevant projects for the target role and update workflow state.
    """
    state.selected_projects = projects_chain.invoke(
        {
            "candidate_profile": state.candidate.model_dump_json(indent=2),
            "candidate_analysis": state.candidate_analysis.model_dump_json(indent=2)
            if state.candidate_analysis is not None
            else "",
            "jd_analysis": state.jd_analysis.model_dump_json(indent=2)
            if state.jd_analysis is not None
            else "",
        }
    ).selected_projects

    return state
