from pydantic import BaseModel, EmailStr, Field


class Experience(BaseModel):
    company: str
    role: str
    duration: str
    description: list[str] = Field(default_factory=list)


class Project(BaseModel):
    title: str
    technologies: list[str] = Field(default_factory=list)
    description: list[str] = Field(default_factory=list)
    github_url: str | None = None
    live_url: str | None = None


class Certification(BaseModel):
    name: str
    issuer: str
    year: int | None = None


class Education(BaseModel):
    degree: str
    institution: str
    graduation_year: int | None = None
    cgpa: float | None = None


class Candidate(BaseModel):
    # Personal Information
    full_name: str
    email: EmailStr
    phone: str
    location: str
    linkedin: str | None = None
    github: str | None = None
    portfolio: str | None = None

    # Career Information
    current_role: str
    years_of_experience: float = 0.0

    # Resume Sections
    education: list[Education] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)
    experience: list[Experience] = Field(default_factory=list)
    projects: list[Project] = Field(default_factory=list)
    certifications: list[Certification] = Field(default_factory=list)


class CandidateAnalysis(BaseModel):
    """
    Structured analysis of the candidate profile against the target job.
    """

    core_strengths: list[str] = Field(
        default_factory=list,
        description="Candidate strengths that are directly relevant to the target role.",
    )

    relevant_skills: list[str] = Field(
        default_factory=list,
        description="Skills from the candidate profile that align with the job requirements.",
    )

    matching_skills_with_jd: list[str] = Field(
        default_factory=list,
        description="Skills that clearly match between the candidate profile and the job description.",
    )

    skill_gaps: list[str] = Field(
        default_factory=list,
        description="Missing or weaker skills that may need to be highlighted or developed.",
    )

    relevant_experience: list[str] = Field(
        default_factory=list,
        description="Candidate experience that is most relevant to the target role.",
    )

    relevant_projects: list[str] = Field(
        default_factory=list,
        description="Projects that are most relevant to the target role.",
    )

    relevant_certifications: list[str] = Field(
        default_factory=list,
        description="Certifications that support the target role.",
    )

    overall_suitability_summary: str = Field(
        default="",
        description="Concise summary describing the candidate's overall fit for the role.",
    )