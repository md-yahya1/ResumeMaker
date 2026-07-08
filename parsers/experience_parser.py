from langchain_core.output_parsers import PydanticOutputParser

from models.experience_enhancement import EnhancedExperience


def get_experience_parser() -> PydanticOutputParser:
    """
    Build the parser for structured experience enhancement output.
    """

    return PydanticOutputParser(pydantic_object=EnhancedExperience)
