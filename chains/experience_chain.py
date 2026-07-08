from langchain_core.runnables import RunnableSerializable

from config import get_llm
from models.experience_enhancement import EnhancedExperience
from prompts.experience_prompt import EXPERIENCE_PROMPT
from parsers.experience_parser import get_experience_parser
from utils.structured_chain import build_structured_chain


def get_experience_chain() -> RunnableSerializable:
    """
    Create the LCEL chain for experience enhancement.
    """
    llm = get_llm()
    parser = get_experience_parser()

    return build_structured_chain(
        prompt=EXPERIENCE_PROMPT,
        llm=llm,
        output_model=EnhancedExperience,
        parser=parser,
    )
