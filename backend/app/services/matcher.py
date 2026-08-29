import re

from app.services.skills import extract_skills


STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "are", "you",
    "your", "will", "our", "have", "has", "job", "role", "work", "years",
    "into", "using", "about", "their", "they", "who", "all", "can",
}


def tokens(text: str) -> set[str]:
    words = re.findall(r"[a-zA-Z][a-zA-Z0-9+#.-]{2,}", text.lower())
    return {word for word in words if word not in STOPWORDS}


def keyword_score(resume: str, job: str) -> float:
    job_tokens = tokens(job)
    if not job_tokens:
        return 0.0
    resume_tokens = tokens(resume)
    overlap = len(job_tokens & resume_tokens)
    return round(100 * overlap / len(job_tokens), 2)


def signal_score(resume: str, job: str) -> float:
    resume_lower = resume.lower()
    job_lower = job.lower()

    signals = 0
    total = 4

    if re.search(r"\b\d+\+?\s*(years?|yrs?)\b", resume_lower):
        signals += 1
    if "b.tech" in resume_lower or "bachelor" in resume_lower or "computer science" in resume_lower:
        signals += 1
    if "project" in resume_lower:
        signals += 1
    if any(word in resume_lower for word in ("intern", "internship", "experience")) and (
        "experience" in job_lower or "intern" in job_lower
    ):
        signals += 1

    return round(100 * signals / total, 2)


def analyze_resume(resume: str, job: str) -> dict:
    resume_skills = extract_skills(resume)
    job_skills = extract_skills(job)

    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)

    skill_score = 100.0 if not job_skills else round(100 * len(matched) / len(job_skills), 2)
    kw_score = keyword_score(resume, job)
    exp_score = signal_score(resume, job)

    final = round(
        skill_score * 0.60 +
        kw_score * 0.25 +
        exp_score * 0.15,
        2,
    )

    suggestions = []
    if missing:
        suggestions.append(
            "Consider adding evidence for these job-relevant skills: "
            + ", ".join(missing[:8]) + "."
        )
    if kw_score < 50:
        suggestions.append(
            "Mirror important job-description terminology where it truthfully "
            "describes your experience."
        )
    if "project" not in resume.lower():
        suggestions.append("Add 2–3 relevant projects with measurable outcomes.")
    if not re.search(r"\b\d+\+?\s*(years?|yrs?)\b", resume.lower()):
        suggestions.append("Make relevant experience duration explicit when applicable.")

    return {
        "match_score": final,
        "skill_score": skill_score,
        "keyword_score": kw_score,
        "experience_signal_score": exp_score,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestions": suggestions,
    }
