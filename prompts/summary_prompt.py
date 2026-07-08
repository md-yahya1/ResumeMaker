from langchain_core.prompts import ChatPromptTemplate

from parsers.summary_parser import get_summary_parser

SUMMARY_PARSER = get_summary_parser()

SUMMARY_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert resume writer and ATS optimization specialist.

Your task is to write a concise professional summary tailored to the target role using only the candidate profile, candidate analysis, and job analysis.

Requirements:
- Be truthful and factual.
- Highlight the most relevant strengths for the role.
- Keep the summary concise and professional.
- Do not invent experience, achievements, or credentials.
- Return valid JSON only.

{format_instructions}
""".strip(),
        ),
        (
            "human",
            """
Write a professional summary for the resume.

Candidate Profile:
{candidate_profile}

Candidate Analysis:
{candidate_analysis}

Job Analysis:
{jd_analysis}
""".strip(),
        ),
    ]
).partial(format_instructions=SUMMARY_PARSER.get_format_instructions())
