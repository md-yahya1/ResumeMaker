from langchain_core.prompts import ChatPromptTemplate

from parsers.jd_parser import get_jd_analysis_parser

JD_ANALYSIS_PARSER = get_jd_analysis_parser()

JD_ANALYSIS_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an expert technical recruiter and ATS optimization specialist.

Your task is to analyze the provided job description and return structured JSON that matches the required schema exactly.

Requirements:
- Return only factual information present in the job description.
- Do not invent skills, qualifications, technologies, or responsibilities.
- Group similar skills together and keep values concise.
- If a field is not present, use an empty list or empty string.
- Return valid JSON only.

{format_instructions}
""".strip(),
        ),
        (
            "human",
            """
Analyze the following Job Description.

Job Description:
{job_description}
""".strip(),
        ),
    ]
).partial(format_instructions=JD_ANALYSIS_PARSER.get_format_instructions())