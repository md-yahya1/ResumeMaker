from langchain_core.runnables import RunnableSerializable

from config import get_llm
from models.certifications import OrganizedCertifications
from prompts.certifications_prompt import CERTIFICATIONS_PROMPT
from parsers.certifications_parser import get_certifications_parser
from utils.structured_chain import build_structured_chain


def get_certifications_chain() -> RunnableSerializable:
    """
    Create the LCEL chain for structured certifications organization.
    """
    llm = get_llm()
    parser = get_certifications_parser()

    return build_structured_chain(
        prompt=CERTIFICATIONS_PROMPT,
        llm=llm,
        output_model=OrganizedCertifications,
        parser=parser,
    )
