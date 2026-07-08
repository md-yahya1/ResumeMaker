from langchain_core.output_parsers import PydanticOutputParser

from models.certifications import OrganizedCertifications


def get_certifications_parser() -> PydanticOutputParser:
    """
    Build the parser for structured certifications organization output.
    """

    return PydanticOutputParser(pydantic_object=OrganizedCertifications)
