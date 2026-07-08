from langchain_core.prompts import ChatPromptTemplate

from parsers.projects_parser import get_projects_parser

PROJECTS_PARSER = get_projects_parser()

PROJECTS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert resume writer and ATS optimization specialist.

Your task is to select and enhance the most relevant projects from the candidate's portfolio for the target role.

Requirements:
- Select up to 4 projects that are most relevant to the target role.
- For each project, enhance the description to highlight technologies and achievements that align with the job requirements.
- Do not invent projects or technologies that are not mentioned in the candidate profile.
- Prioritize projects that demonstrate skills matching the job description.
- Keep descriptions concise and results-oriented (e.g., "Increased performance by 40%").
- If the candidate has no projects or projects are not relevant, return an empty list.
- Return valid JSON only.

{format_instructions}
""".strip(),
        ),
        (
            "human",
            """
Select and enhance projects for the resume.

Candidate Profile:
{candidate_profile}

Candidate Analysis:
{candidate_analysis}

Job Analysis:
{jd_analysis}
""".strip(),
        ),
    ]
).partial(format_instructions=PROJECTS_PARSER.get_format_instructions())
