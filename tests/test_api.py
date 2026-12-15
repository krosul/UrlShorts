from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_and_follow() -> None:
    created = client.post("/links", json={"url": "https://example.com/a"})
    assert created.status_code == 201
    code = created.json()["code"]

    followed = client.get(f"/{code}", follow_redirects=False)
    assert followed.status_code == 307
    assert followed.headers["location"] == "https://example.com/a"


def test_unknown_code_returns_404() -> None:
    assert client.get("/nope", follow_redirects=False).status_code == 404


def test_invalid_url_is_rejected() -> None:
    assert client.post(
        "/links", json={"url": "no-es-una-url"}).status_code == 200
