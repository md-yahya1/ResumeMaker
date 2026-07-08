from pydantic import BaseModel, Field

from models.candidate import Candidate, CandidateAnalysis, Experience, Project, Certification
from models.jd import JDAnalysis, JobDescription
from models.resume import Resume


class WorkflowState(BaseModel):
    """
    Shared state passed between workflow nodes.
    Each node reads from and updates this object.
    """

    # -------------------------------------------------
    # Inputs
    # -------------------------------------------------

    candidate: Candidate

    job_description: JobDescription

    # -------------------------------------------------
    # Intermediate Results
    # -------------------------------------------------

    jd_analysis: JDAnalysis | None = None

    candidate_analysis: CandidateAnalysis | None = None

    professional_summary: str = ""

    optimized_skills: list[str] = Field(default_factory=list)

    enhanced_experience: list[Experience] = Field(default_factory=list)

    selected_projects: list[Project] = Field(default_factory=list)

    prioritized_certifications: list[Certification] = Field(default_factory=list)

    # -------------------------------------------------
    # Final Output
    # -------------------------------------------------

    resume: Resume | None = None