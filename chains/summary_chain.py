from langchain_core.runnables import RunnableSerializable

from config import get_llm
from models.summary import ProfessionalSummary
from prompts.summary_prompt import SUMMARY_PROMPT
from parsers.summary_parser import get_summary_parser
from utils.structured_chain import build_structured_chain


def get_summary_chain() -> RunnableSerializable:
    """
    Create the LCEL chain for structured professional summary generation.
    """
    llm = get_llm()
    parser = get_summary_parser()

    return build_structured_chain(
        prompt=SUMMARY_PROMPT,
        llm=llm,
        output_model=ProfessionalSummary,
        parser=parser,
    )
