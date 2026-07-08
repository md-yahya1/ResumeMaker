from langchain_core.runnables import RunnableSerializable

from config import get_llm
from models.projects import OptimizedProjects
from prompts.projects_prompt import PROJECTS_PROMPT
from parsers.projects_parser import get_projects_parser
from utils.structured_chain import build_structured_chain


def get_projects_chain() -> RunnableSerializable:
    """
    Create the LCEL chain for structured project optimization.
    """
    llm = get_llm()
    parser = get_projects_parser()

    return build_structured_chain(
        prompt=PROJECTS_PROMPT,
        llm=llm,
        output_model=OptimizedProjects,
        parser=parser,
    )
