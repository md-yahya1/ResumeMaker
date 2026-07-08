from langchain_core.runnables import RunnableSerializable

from config import get_llm
from models.jd import JDAnalysis
from prompts.jd_prompt import JD_ANALYSIS_PROMPT
from parsers.jd_parser import get_jd_analysis_parser
from utils.structured_chain import build_structured_chain


def get_jd_analysis_chain() -> RunnableSerializable:
    """
    Create a production-style LCEL chain for structured JD analysis.

    The chain follows a reusable pattern for future nodes:
    Prompt -> LLM -> Parser -> Pydantic model.
    """
    llm = get_llm()
    parser = get_jd_analysis_parser()

    return build_structured_chain(
        prompt=JD_ANALYSIS_PROMPT,
        llm=llm,
        output_model=JDAnalysis,
        parser=parser,
    )