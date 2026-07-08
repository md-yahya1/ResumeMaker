from langchain_core.prompts import ChatPromptTemplate

from parsers.experience_parser import get_experience_parser

EXPERIENCE_PARSER = get_experience_parser()

EXPERIENCE_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert resume writer focused on experience enhancement.

Your task is to rewrite the candidate's experience into a role-tailored, ATS-friendly format using only the information available in the candidate profile and prior analysis.

Requirements:
- Keep all descriptions truthful and factual.
- Emphasize achievements and responsibilities that align with the target job.
- Preserve the original experience structure.
- Do not invent job titles, companies, or accomplishments.
- Return valid JSON only.

{format_instructions}
""".strip(),
        ),
        (
            "human",
            """
Enhance the candidate's experience for the target role.

Candidate Profile:
{candidate_profile}

Candidate Analysis:
{candidate_analysis}

Job Analysis:
{jd_analysis}

Optimized Skills:
{optimized_skills}
""".strip(),
        ),
    ]
).partial(format_instructions=EXPERIENCE_PARSER.get_format_instructions())
