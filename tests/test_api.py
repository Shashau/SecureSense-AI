
from fastapi.testclient import TestClient
from backend.main import app


client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["project"] == "SecureSense AI"


def test_scan_api(monkeypatch):

    def mock_safe_get(url):
        return {
            "status_code": 200,
            "headers": {
                "Content-Type": "application/json",
                "Server": "TestServer",
                "X-Content-Type-Options": "nosniff",
                "X-Frame-Options": "DENY",
                "Content-Security-Policy": "default-src 'self'"
            }
        }

    monkeypatch.setattr(
        "backend.main.safe_get",
        mock_safe_get
    )

    response = client.post(
        "/scan",
        json={"url": "https://example.com"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["url"] == "https://example.com"
    assert data["status_code"] == 200
    assert "response_time" in data
    assert "security_analysis" in data
    assert "https_analysis" in data
    assert "anomaly_analysis" in data
    assert "ai_analysis" in data


def test_scan_requires_url():
    response = client.post(
        "/scan",
        json={}
    )

    assert response.status_code == 422
