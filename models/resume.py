from pydantic import BaseModel, Field

from models.candidate import (
    Certification,
    Experience,
    Project,
)


class Resume(BaseModel):
    """
    Final generated resume.
    """

    # ----------------------------
    # Profile
    # ----------------------------

    full_name: str

    email: str

    phone: str

    location: str

    linkedin: str | None = None

    github: str | None = None

    portfolio: str | None = None

    # ----------------------------
    # Generated Sections
    # ----------------------------

    professional_summary: str = ""

    technical_skills: list[str] = Field(default_factory=list)

    professional_experience: list[Experience] = Field(default_factory=list)

    projects: list[Project] = Field(default_factory=list)

    certifications: list[Certification] = Field(default_factory=list)