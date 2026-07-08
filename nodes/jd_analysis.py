from models.state import WorkflowState


def analyze_job_description(
    state: WorkflowState,
    jd_chain,
) -> WorkflowState:
    """
    Analyze the job description and update the workflow state.
    """
    state.jd_analysis = jd_chain.invoke(
        {
            "job_description": state.job_description.content,
        }
    )

    return state