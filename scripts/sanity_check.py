"""
Sanity check for the Resume Maker pipeline.

Run: python scripts/sanity_check.py
"""

from __future__ import annotations

import io
import os
import sys
import tempfile
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env")


class CheckResult:
    def __init__(self) -> None:
        self.passed: list[str] = []
        self.failed: list[str] = []
        self.skipped: list[str] = []

    def ok(self, name: str) -> None:
        self.passed.append(name)

    def fail(self, name: str, detail: str) -> None:
        self.failed.append(f"{name}: {detail}")

    def skip(self, name: str, reason: str) -> None:
        self.skipped.append(f"{name}: {reason}")


def _sample_state():
    from models.candidate import (
        Candidate,
        Certification,
        Education,
        Experience,
        Project,
    )
    from models.jd import JobDescription
    from models.state import WorkflowState

    candidate = Candidate(
        full_name="Jane Doe",
        email="jane.doe@example.com",
        phone="+1 555-000-0000",
        location="Austin, TX",
        current_role="Data Analyst",
        years_of_experience=3,
        education=[
            Education(
                degree="B.S. Computer Science",
                institution="University of Texas",
                graduation_year=2021,
                cgpa=3.8,
            )
        ],
        skills=["Python", "SQL", "Pandas", "FastAPI"],
        projects=[
            Project(
                title="Sales Dashboard",
                technologies=["Python", "SQL"],
                description=["Built analytics dashboard", "Reduced reporting time by 50%"],
                github_url="https://github.com/example/sales-dashboard",
            )
        ],
        certifications=[
            Certification(name="IBM Data Science", issuer="IBM", year=2023),
        ],
    )

    job_description = JobDescription(
        content=(
            "Seeking a Data Analyst with Python, SQL, Pandas, and dashboard experience. "
            "Responsibilities include data modeling and reporting."
        )
    )

    state = WorkflowState(candidate=candidate, job_description=job_description)
    state.professional_summary = "Data analyst with 3 years of Python and SQL experience."
    state.optimized_skills = ["Python", "SQL", "Pandas", "FastAPI"]
    state.enhanced_experience = [
        Experience(
            company="Acme Corp",
            role="Data Analyst",
            duration="2021 - Present",
            description=["Built dashboards", "Automated weekly reports"],
        )
    ]
    state.selected_projects = candidate.projects
    state.prioritized_certifications = candidate.certifications
    return state


def check_dependencies(result: CheckResult) -> None:
    checks = {
        "pydantic": "pydantic",
        "streamlit": "streamlit",
        "pypdf": "pypdf",
        "python-docx": "docx",
        "reportlab": "reportlab",
    }
    for label, module in checks.items():
        try:
            __import__(module)
            result.ok(f"dependency:{label}")
        except ImportError as exc:
            result.fail(f"dependency:{label}", str(exc))

    from utils.docx_import import docx_available
    from utils.reportlab_import import reportlab_available

    if docx_available():
        result.ok("docx_import_helper")
    else:
        result.fail("docx_import_helper", "python-docx not usable")

    if reportlab_available():
        result.ok("reportlab_import_helper")
    else:
        result.fail("reportlab_import_helper", "reportlab not usable")


def check_ui_builders(result: CheckResult) -> None:
    from ui.builders import build_candidate, build_job_description, build_workflow_state

    candidate, err = build_candidate(
        full_name="Jane Doe",
        email="jane@example.com",
        phone="",
        location="",
        current_role="",
        years_of_experience="2",
        education_entries=[{"degree": "B.S.", "institution": "UT", "graduation_year": "2021", "cgpa": ""}],
        skills_text="Python, SQL",
        project_entries=[],
        certification_entries=[],
    )
    if err or candidate is None:
        result.fail("ui_builders", err or "candidate is None")
        return

    jd, jd_err = build_job_description("Sample job description text.")
    if jd_err or jd is None:
        result.fail("ui_builders", jd_err or "jd is None")
        return

    state = build_workflow_state(candidate, jd)
    if state.candidate.full_name != "Jane Doe":
        result.fail("ui_builders", "workflow state candidate mismatch")
        return

    result.ok("ui_builders")


def check_validation(result: CheckResult) -> None:
    from nodes.validation import validate_input

    state = _sample_state()
    try:
        validate_input(state)
        result.ok("validation_happy_path")
    except Exception as exc:
        result.fail("validation_happy_path", str(exc))

    bad_state = state.model_copy(deep=True)
    bad_state.candidate.skills = []
    try:
        validate_input(bad_state)
        result.fail("validation_missing_skills", "expected ValueError")
    except ValueError:
        result.ok("validation_missing_skills")


def check_resume_assembly(result: CheckResult) -> None:
    from nodes.resume_assembly import assemble_resume

    state = _sample_state()
    assembled = assemble_resume(state)
    if assembled.resume is None or not assembled.resume.full_name:
        result.fail("resume_assembly", "resume not assembled")
        return
    result.ok("resume_assembly")


def check_exporters(result: CheckResult) -> None:
    from exporters.resume_exporter import ResumeExporter
    from nodes.resume_assembly import assemble_resume

    state = assemble_resume(_sample_state())
    assert state.resume is not None

    with tempfile.TemporaryDirectory() as tmp:
        exporter = ResumeExporter(output_dir=tmp)
        exports = exporter.export_all(state.resume, filename_prefix="sanity_test")

        for fmt in ("json", "docx", "pdf"):
            path = exports.get(fmt)
            if isinstance(path, str) and path.startswith("Error"):
                result.fail(f"export:{fmt}", path)
                continue
            if not Path(path).exists() or Path(path).stat().st_size == 0:
                result.fail(f"export:{fmt}", "missing or empty output file")
            else:
                result.ok(f"export:{fmt}")


def check_file_extractors(result: CheckResult) -> None:
    from ui.file_extractors import extract_text_from_bytes

    txt = extract_text_from_bytes(b"Hello resume", "sample.txt")
    if txt != "Hello resume":
        result.fail("file_extractors_txt", "unexpected text")
        return
    result.ok("file_extractors_txt")

    try:
        from utils.docx_import import docx_available

        if not docx_available():
            result.skip("file_extractors_docx", "python-docx unavailable")
        else:
            from docx import Document

            buffer = io.BytesIO()
            doc = Document()
            doc.add_paragraph("DOCX sanity text")
            doc.save(buffer)
            text = extract_text_from_bytes(buffer.getvalue(), "sample.docx")
            if "DOCX sanity text" not in text:
                result.fail("file_extractors_docx", "unexpected docx text")
            else:
                result.ok("file_extractors_docx")
    except Exception as exc:
        result.fail("file_extractors_docx", str(exc))


def check_full_workflow(result: CheckResult) -> None:
    token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
    model_id = os.getenv("MODEL_ID")
    if not token or not model_id:
        result.skip(
            "full_workflow",
            "HUGGINGFACEHUB_API_TOKEN and MODEL_ID not set",
        )
        return

    from workflow import ResumeWorkflow

    state = _sample_state()
    try:
        workflow = ResumeWorkflow()
        output = workflow.invoke(state)
    except Exception as exc:
        result.fail("full_workflow", f"{type(exc).__name__}: {exc}")
        traceback.print_exc()
        return

    if output.resume is None:
        result.fail("full_workflow", "resume is None after invoke")
        return
    if not output.professional_summary:
        result.fail("full_workflow", "professional_summary empty")
        return

    result.ok("full_workflow")


def main() -> int:
    result = CheckResult()

    print("Running Resume Maker sanity checks...\n")

    for check in (
        check_dependencies,
        check_ui_builders,
        check_validation,
        check_resume_assembly,
        check_exporters,
        check_file_extractors,
        check_full_workflow,
    ):
        try:
            check(result)
        except Exception as exc:
            result.fail(check.__name__, f"{type(exc).__name__}: {exc}")
            traceback.print_exc()

    if result.passed:
        print("PASSED")
        for item in result.passed:
            print(f"  [ok] {item}")

    if result.skipped:
        print("\nSKIPPED")
        for item in result.skipped:
            print(f"  [skip] {item}")

    if result.failed:
        print("\nFAILED")
        for item in result.failed:
            print(f"  [fail] {item}")

    print(
        f"\nSummary: {len(result.passed)} passed, "
        f"{len(result.failed)} failed, {len(result.skipped)} skipped"
    )

    return 1 if result.failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
