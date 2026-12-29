import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, follow_redirects=False)


def test_health_reports_version():
    assert client.get("/health").json() == {"status": "ok", "version": app.version}


def test_create_then_follow():
    made = client.post("/links", json={"url": "https://example.com/page"})
    assert made.status_code == 201
    reply = client.get(f"/{made.json()['code']}")
    assert reply.status_code == 307
    assert reply.headers["location"] == "https://example.com/page"


@pytest.mark.parametrize("url", ["not a url", "javascript:alert(1)", ""])
def test_bad_urls_are_rejected(url):
    assert client.post("/links", json={"url": url}).status_code == 422


def test_unknown_code_is_404():
    assert client.get("/nothing-here").status_code == 404
