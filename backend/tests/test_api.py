from io import BytesIO

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_analyze_txt():
    resume = b"Python FastAPI SQL Docker developer. B.Tech Computer Science. Project experience."
    job = "Python FastAPI Docker SQL developer"

    response = client.post(
        "/api/analyze",
        files={"resume": ("resume.txt", BytesIO(resume), "text/plain")},
        data={"job_description": job},
    )

    assert response.status_code == 200
    data = response.json()
    assert "match_score" in data
    assert data["filename"] == "resume.txt"


def test_rejects_invalid_extension():
    response = client.post(
        "/api/analyze",
        files={"resume": ("resume.exe", BytesIO(b"bad"), "application/octet-stream")},
        data={"job_description": "Python developer"},
    )
    assert response.status_code == 400
