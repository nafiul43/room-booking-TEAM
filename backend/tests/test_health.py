from fastapi.testclient import TestClient

from roombooker.api import app

client = TestClient(app)


def test_health_answers_ok_with_and_without_user_header():
    assert client.get("/api/health").json() == {"status": "ok"}
    response = client.get("/api/health", headers={"X-User": "Sam"})
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_health_uses_no_database(monkeypatch, tmp_path):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{tmp_path}/missing/dir/x.db")
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
