# Resume Maker

AI-powered resume tailoring tool. Upload or manually enter your profile, paste a job description, and get a tailored resume exported as JSON, DOCX, and PDF.

## Features

- **Streamlit UI** — step-by-step wizard: upload/manual entry → profile review → job description → results
- **AI Tailoring** — LangChain pipeline powered by a Hugging Face LLM rewrites and optimises each resume section for the target role
- **Fallback Mode** — if the LLM is unavailable (network/quota issue), the resume is assembled directly from your profile data so you always get output
- **Multi-format export** — JSON, DOCX (python-docx), and PDF (ReportLab)
- **Job Description Upload** — paste text or upload PDF/DOCX/TXT

## Workflow

```
input_validation
       │
       ▼
  jd_analysis              → extracts skills, keywords, and role expectations
       │
       ▼
candidate_analysis         → matches profile against the JD; finds gaps and strengths
       │
       ▼
summary_generation         → role-aligned professional summary
       │
       ▼
skills_optimization        → skills grouped and ordered by relevance
       │
       ▼
experience_enhancement     → ATS-friendly bullets for each role
       │
       ▼
projects_generation        → most relevant projects selected and rewritten
       │
       ▼
certifications_organization → certifications ranked by relevance
       │
       ▼
final_assembly             → assembles the final resume  [fallback: direct assembly]
       │
       ▼
export (JSON, DOCX, PDF)   → saved to output/
```

## Setup

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd ResumeMaker
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**

   Create a `.env` file in the project root:
   ```env
   HUGGINGFACEHUB_API_TOKEN=your_hf_token_here
   MODEL_ID=Qwen/Qwen2.5-7B-Instruct
   ```

   Optional:
   ```env
   TEMPERATURE=0.2
   MAX_NEW_TOKENS=2048
   EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
   CHROMA_DB_PATH=./data/chroma_db
   ```

5. **Run the Streamlit app**
   ```bash
   streamlit run streamlit_app.py
   ```

   Or run the pipeline directly via Python:
   ```bash
   python main.py
   ```

6. **Check the output**

   Generated files are written to:
   - `output/json/`
   - `output/docx/`
   - `output/pdf/`

## Sanity Check

Run this to verify all dependencies and the pipeline (without a live LLM call):
```bash
python scripts/sanity_check.py
```

## Tech Stack

| Layer | Tools |
|-------|-------|
| UI | Streamlit |
| Orchestration | LangChain sequential workflow |
| LLM | Hugging Face Inference API (`langchain-huggingface`) |
| Data validation | Pydantic |
| Export | JSON, python-docx, ReportLab (PDF) |
| Config | python-dotenv |

## Recent Changes

- Added **Streamlit wizard UI** with upload, manual entry, profile review, job description, and results steps
- Fixed **session state loss** on the job description step — errors now show inline instead of silently redirecting to an empty form
- Added **fallback resume assembly** (`nodes/fallback_assembly.py`) — produces output even when the LLM is unreachable
- Job description text now persists across Streamlit reruns (e.g. after file upload)

---

*More sections will be added later.*
