import json
import re

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.core.config import settings
from app.database import get_db
from app.schemas import Analysis
from app.services.matcher import analyze_resume
from app.services.parser import extract_text

router = APIRouter(prefix="/api")


@router.get("/health")
def health():
    return {"status": "ok", "service": settings.app_name}


@router.post("/analyze")
async def analyze(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    db: Session = Depends(get_db),
):
    if not job_description.strip():
        raise HTTPException(status_code=400, detail="Job description is required.")

    content = await resume.read()

    max_bytes = settings.max_upload_mb * 1024 * 1024
    if len(content) > max_bytes:
        raise HTTPException(
            status_code=413,
            detail=f"Resume exceeds the {settings.max_upload_mb} MB limit.",
        )

    try:
        resume_text = extract_text(resume.filename or "resume.txt", content)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Could not parse the resume.") from exc

    if not resume_text:
        raise HTTPException(status_code=400, detail="No readable text found in resume.")

    result = analyze_resume(resume_text, job_description)

    first_line = job_description.strip().splitlines()[0][:255]
    job_title = re.sub(r"(?i)^(job title|position|role)\s*:\s*", "", first_line).strip()
    job_title = job_title or "Unknown"

    record = Analysis(
        filename=resume.filename or "resume",
        job_title=job_title,
        match_score=result["match_score"],
        matched_skills=json.dumps(result["matched_skills"]),
        missing_skills=json.dumps(result["missing_skills"]),
        suggestions=json.dumps(result["suggestions"]),
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "id": record.id,
        "filename": record.filename,
        "job_title": record.job_title,
        **result,
    }


@router.get("/analyses")
def analyses(db: Session = Depends(get_db)):
    rows = db.query(Analysis).order_by(Analysis.created_at.desc()).limit(20).all()
    return [
        {
            "id": row.id,
            "filename": row.filename,
            "job_title": row.job_title,
            "match_score": row.match_score,
            "created_at": row.created_at.isoformat(),
        }
        for row in rows
    ]
