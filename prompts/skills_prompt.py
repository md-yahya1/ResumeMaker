from langchain_core.prompts import ChatPromptTemplate

from parsers.skills_parser import get_skills_parser

SKILLS_PARSER = get_skills_parser()

SKILLS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert resume strategist focused on ATS optimization.

Your task is to produce a concise, role-tailored list of skills that best represents the candidate's profile for the target job.

Requirements:
- Use only information present in the candidate profile and analysis.
- Prioritize skills that align with the job description.
- Keep the list concise and relevant.
- Do not invent skills.
- Return valid JSON only.

{format_instructions}
""".strip(),
        ),
        (
            "human",
            """
Optimize the candidate's skills for the target role.

Candidate Profile:
{candidate_profile}

Candidate Analysis:
{candidate_analysis}

Job Analysis:
{jd_analysis}
""".strip(),
        ),
    ]
).partial(format_instructions=SKILLS_PARSER.get_format_instructions())
