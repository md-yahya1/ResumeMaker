from langchain_core.output_parsers import PydanticOutputParser

from models.skills import OptimizedSkills


def get_skills_parser() -> PydanticOutputParser:
    """
    Build the parser for structured skill optimization output.
    """

    return PydanticOutputParser(pydantic_object=OptimizedSkills)
