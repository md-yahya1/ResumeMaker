from langchain_core.output_parsers import PydanticOutputParser

from models.projects import OptimizedProjects


def get_projects_parser() -> PydanticOutputParser:
    """
    Build the parser for structured project optimization output.
    """

    return PydanticOutputParser(pydantic_object=OptimizedProjects)
