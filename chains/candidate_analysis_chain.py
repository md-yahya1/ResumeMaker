from langchain_core.runnables import RunnableSerializable

from config import get_llm
from models.candidate import CandidateAnalysis
from prompts.candidate_analysis_prompt import CANDIDATE_ANALYSIS_PROMPT
from parsers.candidate_analysis_parser import get_candidate_analysis_parser
from utils.structured_chain import build_structured_chain


def get_candidate_analysis_chain() -> RunnableSerializable:
    """
    Create the LCEL chain for structured candidate analysis.
    """
    llm = get_llm()
    parser = get_candidate_analysis_parser()

    return build_structured_chain(
        prompt=CANDIDATE_ANALYSIS_PROMPT,
        llm=llm,
        output_model=CandidateAnalysis,
        parser=parser,
    )
