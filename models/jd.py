from pydantic import BaseModel, Field


class JobDescription(BaseModel):
    """
    Raw Job Description provided by the user.
    """

    content: str = Field(
        description="Complete job description provided by the recruiter."
    )


class JDAnalysis(BaseModel):
    """
    Structured information extracted from the Job Description.
    """

    job_title: str = Field(
        default="",
        description="Target job title mentioned in the job description."
    )

    required_skills: list[str] = Field(
        default_factory=list,
        description="Mandatory technical skills required for the role."
    )

    preferred_skills: list[str] = Field(
        default_factory=list,
        description="Optional or preferred technical skills."
    )

    technologies: list[str] = Field(
        default_factory=list,
        description="Programming languages, frameworks, libraries, databases, cloud platforms and tools mentioned."
    )

    responsibilities: list[str] = Field(
        default_factory=list,
        description="Primary responsibilities expected from the candidate."
    )

    qualifications: list[str] = Field(
        default_factory=list,
        description="Educational qualifications, certifications or experience requirements."
    )

    ats_keywords: list[str] = Field(
        default_factory=list,
        description="Important ATS keywords that should ideally appear in the resume."
    )

    domain: str = Field(
        default="",
        description="Industry or technical domain of the job."
    )

    seniority: str = Field(
        default="",
        description="Expected experience level such as Intern, Junior, Mid-Level, Senior, Lead or Manager."
    )