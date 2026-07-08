from pydantic import BaseModel, Field

from models.candidate import Project


class OptimizedProjects(BaseModel):
    """
    Structured projects optimization output tailored to a target role.
    """

    selected_projects: list[Project] = Field(
        default_factory=list,
        description="A curated list of up to 4 projects most relevant to the target role, with enhanced descriptions tailored to the job requirements.",
    )
