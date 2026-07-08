from langchain_core.prompts import ChatPromptTemplate

from parsers.candidate_analysis_parser import get_candidate_analysis_parser

CANDIDATE_ANALYSIS_PARSER = get_candidate_analysis_parser()

CANDIDATE_ANALYSIS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert technical resume strategist.

Your task is to analyze the candidate profile against the job analysis and return structured JSON that matches the required schema exactly.

Requirements:
- Use only information present in the candidate profile and the job analysis.
- Do not invent experience, projects, certifications, or skills.
- Highlight evidence that supports fit for the role.
- Identify gaps carefully and factually.
- If a field is not present, use an empty list or empty string.
- Return valid JSON only.

{format_instructions}
""".strip(),
        ),
        (
            "human",
            """
Analyze the candidate profile against the job analysis.

Candidate Profile:
{candidate_profile}

Job Analysis:
{jd_analysis}
""".strip(),
        ),
    ]
).partial(format_instructions=CANDIDATE_ANALYSIS_PARSER.get_format_instructions())
