"""Best-effort heuristic parsing of resume plain text into form fields."""

import re

from ui.builders import parse_comma_separated


SECTION_HEADERS = {
    "skills": re.compile(
        r"^(technical\s+skills|skills|core\s+competencies|technologies)\s*:?\s*$",
        re.IGNORECASE,
    ),
    "education": re.compile(r"^(education|academic\s+background)\s*:?\s*$", re.IGNORECASE),
    "projects": re.compile(r"^(projects|personal\s+projects|key\s+projects)\s*:?\s*$", re.IGNORECASE),
    "certifications": re.compile(
        r"^(certifications?|licenses?|credentials)\s*:?\s*$",
        re.IGNORECASE,
    ),
    "experience": re.compile(
        r"^(experience|work\s+experience|professional\s+experience|employment)\s*:?\s*$",
        re.IGNORECASE,
    ),
}

EMAIL_PATTERN = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
PHONE_PATTERN = re.compile(
    r"(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?)?\d{3}[\s.-]?\d{4,}"
)
URL_PATTERN = re.compile(r"https?://[^\s]+", re.IGNORECASE)
YEAR_PATTERN = re.compile(r"\b(19|20)\d{2}\b")


def _split_sections(text: str) -> dict[str, list[str]]:
    sections: dict[str, list[str]] = {"header": []}
    current = "header"

    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue

        matched_key = None
        for key, pattern in SECTION_HEADERS.items():
            if pattern.match(stripped):
                matched_key = key
                break

        if matched_key:
            current = matched_key
            sections.setdefault(current, [])
            continue

        sections.setdefault(current, []).append(stripped)

    return sections


def _guess_name(header_lines: list[str], email: str) -> str:
    for line in header_lines[:5]:
        if EMAIL_PATTERN.search(line) or PHONE_PATTERN.search(line) or URL_PATTERN.search(line):
            continue
        if len(line.split()) <= 5 and not line.startswith(("-", "•", "*")):
            return line.strip()
    if email and "@" in email:
        local = email.split("@", 1)[0]
        return local.replace(".", " ").replace("_", " ").title()
    return ""


def _parse_skills(section_lines: list[str]) -> list[str]:
    if not section_lines:
        return []

    joined = " ".join(section_lines)
    if "," in joined or ";" in joined:
        delimiter = ";" if ";" in joined and "," not in joined else ","
        return parse_comma_separated(joined.replace(";", ","))

    skills: list[str] = []
    for line in section_lines:
        cleaned = re.sub(r"^[-•*]\s*", "", line).strip()
        if cleaned:
            skills.append(cleaned)
    return skills


def _parse_education(section_lines: list[str]) -> list[dict]:
    if not section_lines:
        return []

    entries: list[dict] = []
    current: dict = {"degree": "", "institution": "", "graduation_year": "", "cgpa": ""}

    for line in section_lines:
        if line.startswith(("-", "•", "*")) and current.get("degree"):
            entries.append(current)
            current = {"degree": "", "institution": "", "graduation_year": "", "cgpa": ""}

        cleaned = re.sub(r"^[-•*]\s*", "", line).strip()
        year_match = YEAR_PATTERN.search(cleaned)
        cgpa_match = re.search(r"\b(?:CGPA|GPA)\s*[:\-]?\s*(\d(?:\.\d+)?)", cleaned, re.IGNORECASE)

        if not current["degree"]:
            current["degree"] = cleaned
        elif not current["institution"]:
            current["institution"] = cleaned

        if year_match and not current["graduation_year"]:
            current["graduation_year"] = year_match.group(0)
        if cgpa_match and not current["cgpa"]:
            current["cgpa"] = cgpa_match.group(1)

    if current.get("degree"):
        entries.append(current)

    return entries


def _parse_projects(section_lines: list[str]) -> list[dict]:
    if not section_lines:
        return []

    projects: list[dict] = []
    current: dict | None = None

    for line in section_lines:
        is_title = not line.startswith(("-", "•", "*"))
        if is_title:
            if current:
                projects.append(current)
            github_url = ""
            url_match = URL_PATTERN.search(line)
            if url_match and "github" in url_match.group(0).lower():
                github_url = url_match.group(0)
            title = URL_PATTERN.sub("", line).strip(" -|")
            current = {
                "title": title,
                "technologies": "",
                "description": "",
                "github_url": github_url,
            }
            continue

        if current is None:
            continue

        cleaned = re.sub(r"^[-•*]\s*", "", line).strip()
        if re.search(r"\b(technologies|tech stack|stack)\b", cleaned, re.IGNORECASE):
            tech_part = re.split(r":", cleaned, maxsplit=1)
            current["technologies"] = tech_part[-1].strip()
        else:
            existing = current.get("description") or ""
            current["description"] = f"{existing}\n{cleaned}".strip()

    if current:
        projects.append(current)

    return projects


def _parse_certifications(section_lines: list[str]) -> list[dict]:
    if not section_lines:
        return []

    entries: list[dict] = []
    for line in section_lines:
        cleaned = re.sub(r"^[-•*]\s*", "", line).strip()
        if not cleaned:
            continue

        year = ""
        year_match = YEAR_PATTERN.search(cleaned)
        if year_match:
            year = year_match.group(0)
            cleaned = cleaned.replace(year, "").strip(" ,-|")

        parts = [part.strip() for part in re.split(r"[|\-–—]", cleaned) if part.strip()]
        name = parts[0] if parts else cleaned
        issuer = parts[1] if len(parts) > 1 else ""

        entries.append({"name": name, "issuer": issuer, "year": year})

    return entries


def parse_resume_text(text: str) -> dict:
    """
    Parse resume plain text into a dictionary that maps to Streamlit form fields.
    """
    sections = _split_sections(text)
    header_lines = sections.get("header", [])
    header_blob = "\n".join(header_lines)

    email_match = EMAIL_PATTERN.search(header_blob)
    email = email_match.group(0) if email_match else ""

    phone_match = PHONE_PATTERN.search(header_blob)
    phone = phone_match.group(0).strip() if phone_match else ""

    full_name = _guess_name(header_lines, email)

    location = ""
    for line in header_lines[1:6]:
        if EMAIL_PATTERN.search(line) or PHONE_PATTERN.search(line) or URL_PATTERN.search(line):
            continue
        if line == full_name:
            continue
        if len(line) < 60 and not line.startswith(("-", "•")):
            location = line
            break

    current_role = ""
    experience_lines = sections.get("experience", [])
    if experience_lines:
        current_role = experience_lines[0]

    skills = _parse_skills(sections.get("skills", []))
    education = _parse_education(sections.get("education", []))
    projects = _parse_projects(sections.get("projects", []))
    certifications = _parse_certifications(sections.get("certifications", []))

    return {
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "location": location,
        "current_role": current_role,
        "years_of_experience": "",
        "skills_text": ", ".join(skills),
        "education_entries": education,
        "project_entries": projects,
        "certification_entries": certifications,
    }
