from langchain_core.runnables import RunnableSerializable

from config import get_llm
from models.skills import OptimizedSkills
from prompts.skills_prompt import SKILLS_PROMPT
from parsers.skills_parser import get_skills_parser
from utils.structured_chain import build_structured_chain


def get_skills_chain() -> RunnableSerializable:
    """
    Create the LCEL chain for optimized skill selection.
    """
    llm = get_llm()
    parser = get_skills_parser()

    return build_structured_chain(
        prompt=SKILLS_PROMPT,
        llm=llm,
        output_model=OptimizedSkills,
        parser=parser,
    )
