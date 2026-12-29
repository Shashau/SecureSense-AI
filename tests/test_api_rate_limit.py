
from fastapi.testclient import TestClient

from backend.main import app
from security.rate_limiter import RateLimiter


client = TestClient(app)


def test_scan_rate_limit(monkeypatch):

    monkeypatch.setattr(
        "backend.main.rate_limiter",
        RateLimiter(max_requests=2)
    )

    calls = []

    def mock_safe_get(url):
        calls.append(url)

        return {
            "status_code": 200,
            "headers": {
                "Content-Type": "application/json"
            }
        }

    monkeypatch.setattr(
        "backend.main.safe_get",
        mock_safe_get
    )

    for _ in range(2):
        response = client.post(
            "/scan",
            json={"url": "https://example.com"}
        )

        assert response.status_code == 200

    response = client.post(
        "/scan",
        json={"url": "https://example.com"}
    )

    assert response.status_code == 429
    assert "Retry-After" in response.headers

    assert 1 <= int(
        response.headers["Retry-After"]
    ) <= 60

    assert len(calls) == 2

    assert response.json()["detail"] == (
        "Too many scan requests. Please try again later."
    )


def test_home_remains_accessible(monkeypatch):

    monkeypatch.setattr(
        "backend.main.rate_limiter",
        RateLimiter(max_requests=1)
    )

    monkeypatch.setattr(
        "backend.main.safe_get",
        lambda url: {
            "status_code": 200,
            "headers": {}
        }
    )

    client.post(
        "/scan",
        json={"url": "https://example.com"}
    )

    blocked = client.post(
        "/scan",
        json={"url": "https://example.com"}
    )

    assert blocked.status_code == 429
    assert client.get("/").status_code == 200
