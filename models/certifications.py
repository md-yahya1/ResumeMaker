from pydantic import BaseModel, Field

from models.candidate import Certification


class OrganizedCertifications(BaseModel):
    """
    Structured certifications organization output tailored to a target role.
    """

    prioritized_certifications: list[Certification] = Field(
        default_factory=list,
        description="A curated list of certifications ranked by relevance to the target role, with most relevant first.",
    )
