from app.services.matcher import analyze_resume


def test_matching_skills_are_detected():
    resume = "Python FastAPI SQL Docker React developer with B.Tech Computer Science. Project experience."
    job = "Looking for Python FastAPI SQL Docker developer."

    result = analyze_resume(resume, job)

    assert result["match_score"] > 50
    assert "python" in result["matched_skills"]
    assert "fastapi" in result["matched_skills"]
    assert "docker" in result["matched_skills"]


def test_missing_skills_are_reported():
    resume = "Python developer"
    job = "Python Docker Kubernetes AWS developer"

    result = analyze_resume(resume, job)

    assert "python" in result["matched_skills"]
    assert "docker" in result["missing_skills"]
    assert "aws" in result["missing_skills"]


def test_empty_job_is_handled():
    result = analyze_resume("Python developer", "")
    assert result["skill_score"] == 100.0
    assert result["keyword_score"] == 0.0
