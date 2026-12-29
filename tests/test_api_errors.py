
import pytest

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


@pytest.mark.parametrize("url", [
    "",
    "https://example.com/" + "a" * 2048
])
def test_invalid_url_length(url, monkeypatch):
    def mock_safe_get(url):
        pytest.fail("Invalid input reached the scanner")

    monkeypatch.setattr(
        "backend.main.safe_get",
        mock_safe_get
    )

    response = client.post(
        "/scan",
        json={"url": url}
    )

    assert response.status_code == 422


def test_unexpected_error_is_sanitized(monkeypatch):
    def mock_safe_get(url):
        raise RuntimeError("Sensitive internal error")

    monkeypatch.setattr(
        "backend.main.safe_get",
        mock_safe_get
    )

    response = client.post(
        "/scan",
        json={"url": "https://example.com"}
    )

    assert response.status_code == 500

    assert response.json()["detail"] == (
        "An unexpected scan error occurred."
    )

    assert "Sensitive internal error" not in response.text

def test_validation_error_does_not_echo_input():
    sensitive_input = "private-test-value-" * 200

    response = client.post(
        "/scan",
        json={"url": sensitive_input}
    )

    assert response.status_code == 422

    assert response.json() == {
        "detail": "Invalid scan request."
    }

    assert sensitive_input not in response.text
