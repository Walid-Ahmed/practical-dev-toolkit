import os
import tempfile

# Use a throwaway SQLite file so tests never touch your real data
os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(tempfile.mkdtemp(), "test.db")

from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json()["status"] == "ok"


def test_create_and_read_note():
    created = client.post("/notes", json={"text": "learn uv"}).json()
    assert client.get(f"/notes/{created['id']}").json()["text"] == "learn uv"


def test_missing_note_returns_404():
    assert client.get("/notes/9999").status_code == 404
