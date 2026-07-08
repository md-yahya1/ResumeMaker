from langchain_core.prompts import ChatPromptTemplate

from parsers.certifications_parser import get_certifications_parser

CERTIFICATIONS_PARSER = get_certifications_parser()

CERTIFICATIONS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert resume writer and ATS optimization specialist.

Your task is to organize and prioritize the candidate's certifications based on their relevance to the target role.

Requirements:
- Rank certifications by relevance to the target role (most relevant first).
- Include only certifications that are relevant or tangentially relevant to the role.
- Do not invent certifications that are not mentioned in the candidate profile.
- Prioritize industry-recognized certifications that align with job requirements.
- If the candidate has no certifications or none are relevant, return an empty list.
- Return valid JSON only.

{format_instructions}
""".strip(),
        ),
        (
            "human",
            """
Organize and prioritize certifications for the resume.

Candidate Profile:
{candidate_profile}

Candidate Analysis:
{candidate_analysis}

Job Analysis:
{jd_analysis}
""".strip(),
        ),
    ]
).partial(format_instructions=CERTIFICATIONS_PARSER.get_format_instructions())
