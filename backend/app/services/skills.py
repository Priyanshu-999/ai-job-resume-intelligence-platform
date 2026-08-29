SKILLS = {
    "python", "java", "javascript", "typescript", "c++", "sql",
    "fastapi", "flask", "django", "react", "next.js", "node.js",
    "html", "css", "tailwind", "rest api", "graphql",
    "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
    "machine learning", "deep learning", "nlp", "computer vision",
    "docker", "kubernetes", "aws", "azure", "gcp",
    "git", "github", "linux", "mongodb", "postgresql", "mysql",
    "redis", "ci/cd", "pytest", "unit testing",
    "data structures", "algorithms", "system design",
}


def extract_skills(text: str) -> set[str]:
    normalized = text.lower()
    return {skill for skill in SKILLS if skill in normalized}
