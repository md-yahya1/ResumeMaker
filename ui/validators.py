"""Lightweight UI warnings for optional sections (never blocks execution)."""


def collect_optional_warnings(
    *,
    phone: str,
    location: str,
    current_role: str,
    project_entries: list[dict],
    certification_entries: list[dict],
) -> list[str]:
    warnings: list[str] = []

    if not phone.strip():
        warnings.append("No phone number provided.")
    if not location.strip():
        warnings.append("No location provided.")
    if not current_role.strip():
        warnings.append("No current role provided.")

    has_projects = any((p.get("title") or "").strip() for p in project_entries)
    if not has_projects:
        warnings.append("No projects provided.")

    has_certifications = any((c.get("name") or "").strip() for c in certification_entries)
    if not has_certifications:
        warnings.append("No certifications provided.")

    return warnings
