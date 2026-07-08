from chains.jd_chain import get_jd_analysis_chain
from chains.candidate_analysis_chain import get_candidate_analysis_chain
from chains.summary_chain import get_summary_chain
from chains.skills_chain import get_skills_chain
from chains.experience_chain import get_experience_chain
from chains.projects_chain import get_projects_chain
from chains.certifications_chain import get_certifications_chain

from models.state import WorkflowState

from nodes.validation import validate_input
from nodes.jd_analysis import analyze_job_description
from nodes.candidate_analysis import analyze_candidate
from nodes.summary_generation import generate_summary
from nodes.skills_optimization import optimize_skills
from nodes.experience_enhancement import enhance_experience
from nodes.projects_generation import generate_projects
from nodes.certifications import organize_certifications
from nodes.resume_assembly import assemble_resume


class ResumeWorkflow:

    def __init__(self):

        # Initialize expensive resources once

        self.jd_chain = get_jd_analysis_chain()
        self.candidate_chain = get_candidate_analysis_chain()
        self.summary_chain = get_summary_chain()
        self.skills_chain = get_skills_chain()
        self.experience_chain = get_experience_chain()
        self.projects_chain = get_projects_chain()
        self.certifications_chain = get_certifications_chain()

    def invoke(
        self,
        state: WorkflowState,
    ) -> WorkflowState:

        # Stage 1

        state = validate_input(state)

        # Stage 2

        state = analyze_job_description(
            state,
            self.jd_chain,
        )

        state = analyze_candidate(
            state,
            self.candidate_chain,
        )

        state = generate_summary(
            state,
            self.summary_chain,
        )

        state = optimize_skills(
            state,
            self.skills_chain,
        )

        state = enhance_experience(
            state,
            self.experience_chain,
        )

        state = generate_projects(
            state,
            self.projects_chain,
        )

        state = organize_certifications(
            state,
            self.certifications_chain,
        )

        state = assemble_resume(state)

        return state