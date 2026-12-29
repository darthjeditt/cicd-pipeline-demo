from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, follow_redirects=False)


def test_health_reports_version():
    assert client.get("/health").json() == {"status": "ok", "version": app.version}
