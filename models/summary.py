from pydantic import BaseModel, Field


class ProfessionalSummary(BaseModel):
    """
    Structured professional summary generated for the candidate and role.
    """

    professional_summary: str = Field(
        default="",
        description="A concise, ATS-friendly professional summary tailored to the job description.",
    )
