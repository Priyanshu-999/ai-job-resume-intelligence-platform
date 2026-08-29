# AI Job & Resume Intelligence Platform

A production-style full-stack application that analyzes resumes against job descriptions, extracts skills, calculates a transparent match score, identifies missing skills, and generates actionable improvement suggestions.

## Features

- Resume upload (`PDF`, `TXT`)
- Job description input
- Resume text extraction
- Skill extraction using a configurable skill dictionary
- Job/resume matching with:
  - skill overlap
  - keyword overlap
  - experience/education signals
  - weighted match score
- Missing and matched skills
- Improvement suggestions
- REST API with FastAPI
- React + Vite frontend
- SQLite database for analysis history
- Unit/API tests with pytest
- Frontend tests with Vitest
- Docker + Docker Compose
- GitHub Actions CI
- Health-check endpoint
- CORS configuration
- Environment-based configuration

## Architecture

```text
                    ┌──────────────────────┐
                    │      React/Vite       │
                    │       Frontend        │
                    └──────────┬───────────┘
                               │ HTTP
                               ▼
                    ┌──────────────────────┐
                    │       FastAPI        │
                    │       Backend        │
                    └───────┬───────┬──────┘
                            │       │
                 ┌──────────┘       └────────────┐
                 ▼                               ▼
        ┌─────────────────┐             ┌─────────────────┐
        │ Resume Parser   │             │ Matching Engine │
        │ PDF/TXT         │             │ Skills/Keywords│
        └─────────────────┘             └────────┬────────┘
                                                  │
                                                  ▼
                                         ┌─────────────────┐
                                         │ SQLite Database │
                                         └─────────────────┘
```

## Project Structure

```text
ai-job-resume-intelligence-platform/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes.py
│   │   ├── core/
│   │   │   └── config.py
│   │   ├── services/
│   │   │   ├── matcher.py
│   │   │   ├── parser.py
│   │   │   └── skills.py
│   │   ├── database.py
│   │   ├── main.py
│   │   └── schemas.py
│   ├── tests/
│   │   ├── test_api.py
│   │   └── test_matcher.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── AnalysisForm.jsx
│   │   │   └── ScoreCard.jsx
│   │   ├── App.jsx
│   │   ├── App.test.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── package.json
│   ├── vite.config.js
│   └── Dockerfile
├── .github/
│   └── workflows/
│       └── ci.yml
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

## Local Development

### 1. Clone

```bash
git clone <your-repository-url>
cd ai-job-resume-intelligence-platform
```

### 2. Backend

```bash
cd backend
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install:

```bash
pip install -r requirements.txt
```

Run:

```bash
uvicorn app.main:app --reload
```

Backend:
`http://localhost:8000`

Swagger:
`http://localhost:8000/docs`

### 3. Frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:
`http://localhost:5173`

### 4. Run Tests

Backend:

```bash
cd backend
pytest
```

Frontend:

```bash
cd frontend
npm test
```

### 5. Docker

From the project root:

```bash
docker compose up --build
```

Frontend:
`http://localhost:5173`

Backend:
`http://localhost:8000`

## API

### Health

```http
GET /api/health
```

### Analyze Resume

```http
POST /api/analyze
Content-Type: multipart/form-data
```

Fields:

- `resume`: PDF/TXT file
- `job_description`: text

Example response:

```json
{
  "id": 1,
  "match_score": 78.5,
  "matched_skills": ["python", "fastapi", "sql"],
  "missing_skills": ["docker", "aws"],
  "keyword_score": 72.0,
  "skill_score": 80.0,
  "suggestions": [
    "Add evidence of Docker usage if you have worked with containers.",
    "Highlight measurable project outcomes."
  ]
}
```

## Scoring

The MVP intentionally uses an explainable scoring model rather than pretending to provide a perfect ATS prediction:

```text
Final Score =
    60% Skill Match
  + 25% Keyword Match
  + 15% Experience/Education Signals
```

The scoring engine is deterministic and can later be replaced or enhanced with:

- sentence embeddings
- transformer models
- semantic similarity
- LLM-based resume feedback
- vector databases
- job recommendation models

## Security Notes

For a real deployment, add:

- authentication/authorization
- file size limits
- antivirus/malware scanning
- encrypted storage
- PostgreSQL
- object storage
- rate limiting
- structured logging
- secrets management
- privacy/retention controls

## Future Roadmap

- [ ] User authentication
- [ ] Resume version management
- [ ] Job recommendation engine
- [ ] Semantic embedding similarity
- [ ] LLM-powered resume rewriting
- [ ] LinkedIn/job-board integrations
- [ ] Resume ATS formatting checker
- [ ] Dashboard with historical analytics
- [ ] PostgreSQL + Redis
- [ ] Celery/background processing
- [ ] Cloud deployment

## Portfolio Description

**AI Job & Resume Intelligence Platform** — Full-stack AI/ML application built with React, FastAPI and Python that analyzes resumes against job descriptions, extracts relevant skills, calculates an explainable compatibility score, detects missing skills, and provides actionable career recommendations. Includes automated tests, Docker deployment, REST APIs and GitHub Actions CI.
