from models.candidate import (
    Candidate,
    Education,
    Project,
    Certification,
)

from models.jd import JobDescription

from models.state import WorkflowState

from workflow import ResumeWorkflow
from exporters.resume_exporter import ResumeExporter


def main():

    # -----------------------------
    # Sample Candidate
    # -----------------------------

    candidate = Candidate(
        full_name="Sarah Johnson",
        email="sarah.johnson@gmail.com",
        phone="+1 555-123-4567",
        location="Austin, Texas",
        current_role="Data Analyst",
        years_of_experience=4,
        education=[
            Education(
                degree="B.S. Computer Science",
                institution="University of Texas",
                graduation_year=2021,
                cgpa=3.8,
            )
        ],
        skills=[
            "Python",
            "SQL",
            "Pandas",
            "NumPy",
            "Scikit-learn",
            "Power BI",
            "Tableau",
            "Machine Learning",
            "Git",
            "Docker",
        ],
        projects=[
            Project(
                title="Customer Churn Prediction",
                technologies=[
                    "Python",
                    "Scikit-learn",
                    "Pandas",
                    "XGBoost",
                ],
                description=[
                    "Built a machine learning model to predict customer churn with 91% accuracy.",
                    "Performed feature engineering and hyperparameter tuning.",
                    "Deployed the model as a REST API using FastAPI.",
                ],
                github_url="https://github.com/example/churn-prediction",
            ),
            Project(
                title="Sales Analytics Dashboard",
                technologies=[
                    "Power BI",
                    "SQL",
                    "Python",
                ],
                description=[
                    "Designed interactive dashboards for executive reporting.",
                    "Reduced reporting time by 70% through automation.",
                ],
                github_url="https://github.com/example/sales-dashboard",
            ),
            Project(
                title="Recommendation System",
                technologies=[
                    "Python",
                    "Collaborative Filtering",
                    "FastAPI",
                ],
                description=[
                    "Implemented a recommendation engine for e-commerce products.",
                    "Improved click-through rate by 18%.",
                ],
                github_url="https://github.com/example/recommendation-system",
            ),
        ],
        certifications=[
            Certification(
                name="IBM Data Science Professional Certificate",
                issuer="IBM",
                year=2023,
            ),
            Certification(
                name="Microsoft Azure AI Fundamentals",
                issuer="Microsoft",
                year=2024,
            ),
            Certification(
                name="Machine Learning Specialization",
                issuer="Stanford Online",
                year=2024,
            ),
        ],
    )

    # -----------------------------
    # Sample Job Description
    # -----------------------------

    job_description = JobDescription(
    content="""
    We are seeking a Machine Learning Engineer with strong
    experience in Python, Scikit-learn, Pandas, SQL,
    FastAPI, Docker, and cloud deployment.

    Responsibilities include:

    - Building and deploying ML models
    - Feature engineering
    - Data preprocessing
    - REST API development
    - Model optimization
    - Working with cross-functional teams

    Preferred:
    AWS, Kubernetes, LangChain, Vector Databases.
    """
    )

    # -----------------------------
    # Initial Workflow State
    # -----------------------------

    state = WorkflowState(
        candidate=candidate,
        job_description=job_description,
    )

    # -----------------------------
    # Execute Workflow
    # -----------------------------

    workflow = ResumeWorkflow()

    result = workflow.invoke(state)

    # -----------------------------
    # Output
    # -----------------------------

    print("\n========== JD Analysis ==========\n")
    print(result.jd_analysis.model_dump_json(indent=4))
    print("\n========== Candidate Analysis ==========")
    print(result.candidate_analysis.model_dump_json(indent=4))

    print("\n========== Professional Summary ==========")
    print(result.professional_summary)

    print("\n========== Optimized Skills ==========")
    print(result.optimized_skills)

    print("\n========== Enhanced Experience ==========")
    print(result.enhanced_experience)

    print("\n========== Selected Projects ==========")
    print(result.selected_projects)

    print("\n========== Prioritized Certifications ==========")
    print(result.prioritized_certifications)

    print("\n========== FINAL RESUME ==========")
    print(result.resume.model_dump_json(indent=4))

    # Export to all formats
    print("\n========== EXPORTING RESUME ==========")
    exporter = ResumeExporter(output_dir="output")
    exports = exporter.export_all(result.resume, filename_prefix="john_doe_ai_engineer")
    
    print("\nExport Results:")
    for format_type, path in exports.items():
        if isinstance(path, str) and "Error" in path:
            print(f"  {format_type.upper()}: {path}")
        else:
            print(f"  {format_type.upper()}: {path}")

if __name__ == "__main__":
    main()