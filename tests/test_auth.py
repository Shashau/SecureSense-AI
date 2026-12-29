
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_missing_api_key():
    response = client.post(
        "/scan",
        headers={"X-API-Key": ""},
        json={"url": "https://example.com"}
    )
    assert response.status_code == 401


def test_invalid_api_key():
    response = client.post(
        "/scan",
        headers={"X-API-Key": "incorrect-key"},
        json={"url": "https://example.com"}
    )
    assert response.status_code == 401


def test_unconfigured_api_key(monkeypatch):
    monkeypatch.delenv(
        "SECURESENSE_API_KEY",
        raising=False
    )

    response = client.post(
        "/scan",
        json={"url": "https://example.com"}
    )
    assert response.status_code == 503


def test_public_health_endpoint():
    response = client.get(
        "/",
        headers={"X-API-Key": ""}
    )
    assert response.status_code == 200


def test_completely_absent_api_key():
    request = client.build_request(
        "POST",
        "/scan",
        json={"url": "https://example.com"}
    )

    assert "X-API-Key" not in request.headers

    response = client.send(request)

    assert response.status_code == 401