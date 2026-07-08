from pydantic import BaseModel, Field


class OptimizedSkills(BaseModel):
    """
    Structured skill optimization output tailored to a target role.
    """

    optimized_skills: list[str] = Field(
        default_factory=list,
        description="A role-tailored, ATS-friendly list of skills derived from the candidate profile.",
    )
