from langchain_core.output_parsers import PydanticOutputParser

from models.jd import JDAnalysis


def get_jd_analysis_parser() -> PydanticOutputParser:
    """
    Build the production parser for JD analysis output.

    The parser is intentionally schema-specific so the chain can be reused as a
    template for future structured-output nodes.
    """

    return PydanticOutputParser(pydantic_object=JDAnalysis)
