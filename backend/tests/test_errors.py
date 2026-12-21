import logging

from fastapi.testclient import TestClient

from roombooker.api import create_app

GENERIC_500 = "Something went wrong on the server. Please try again."


def test_unknown_path_answers_404_with_detail():
    client = TestClient(create_app())
    response = client.get("/api/nothing-here")
    assert response.status_code == 404
    body = response.json()
    assert list(body) == ["detail"]
    assert isinstance(body["detail"], str) and body["detail"]


def test_framework_rejection_is_one_readable_sentence():
    client = TestClient(create_app())
    response = client.post("/api/health")
    assert response.status_code == 405
    detail = response.json()["detail"]
    assert isinstance(detail, str) and detail

    app = create_app()

    @app.get("/api/test-number")
    def number(n: int) -> dict:
        return {"n": n}

    response = TestClient(app).get("/api/test-number", params={"n": "abc"})
    assert response.status_code == 422
    detail = response.json()["detail"]
    assert isinstance(detail, str) and detail


def test_unexpected_error_is_generic_and_logged(caplog):
    app = create_app()

    @app.get("/api/test-boom")
    def boom() -> dict:
        raise RuntimeError("secret database text")

    client = TestClient(app, raise_server_exceptions=False)
    with caplog.at_level(logging.ERROR):
        response = client.get("/api/test-boom")
    assert response.status_code == 500
    assert response.json() == {"detail": GENERIC_500}
    assert "secret database text" not in response.text
    assert "secret database text" in caplog.text
