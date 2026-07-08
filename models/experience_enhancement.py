from pydantic import BaseModel, Field

from models.candidate import Experience


class EnhancedExperience(BaseModel):
    """
    Structured experience enhancement output tailored to a target role.
    """

    enhanced_experience: list[Experience] = Field(
        default_factory=list,
        description="Experience entries rewritten and tailored for the target role while staying truthful.",
    )
