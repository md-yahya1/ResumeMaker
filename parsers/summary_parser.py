from langchain_core.output_parsers import PydanticOutputParser

from models.summary import ProfessionalSummary


def get_summary_parser() -> PydanticOutputParser:
    """
    Build the parser for structured professional summary output.
    """

    return PydanticOutputParser(pydantic_object=ProfessionalSummary)
