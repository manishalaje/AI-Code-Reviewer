import os
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

os.environ.setdefault("GROQ_API_KEY", "ci-test-key")

from fastapi.testclient import TestClient
from app.main import app, client as groq_client


def test_health_endpoint():
    response = TestClient(app).get("/")
    assert response.status_code == 200
    assert "Backend running" in response.json()["message"]


def test_upload_returns_ai_review(monkeypatch):
    fake_response = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content="Review generated in test."))]
    )
    monkeypatch.setattr(groq_client.chat.completions, "create", lambda **_kwargs: fake_response)

    response = TestClient(app).post(
        "/upload",
        files={"file": ("sample.py", b"print('hello')", "text/x-python")},
    )
    assert response.status_code == 200
    assert response.json()["feedback"] == "Review generated in test."


def test_upload_rejects_empty_file():
    response = TestClient(app).post(
        "/upload",
        files={"file": ("empty.py", b"", "text/x-python")},
    )
    assert response.status_code == 400
