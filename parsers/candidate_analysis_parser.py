from langchain_core.output_parsers import PydanticOutputParser

from models.candidate import CandidateAnalysis


def get_candidate_analysis_parser() -> PydanticOutputParser:
    """
    Build the parser for structured candidate analysis output.
    """

    return PydanticOutputParser(pydantic_object=CandidateAnalysis)
