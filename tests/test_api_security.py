
import socket
import pytest
import urllib3

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


@pytest.mark.parametrize("url", [
    "http://localhost",
    "http://127.0.0.1",
    "http://192.168.1.1",
    "http://10.0.0.1",
    "http://169.254.169.254",
    "http://[::1]",
    "ftp://example.com",
    "file:///etc/passwd",
    "https://example.com:8080",
    "invalid-url"
])
def test_scan_blocks_unsafe_urls(url, monkeypatch):
    def mock_getaddrinfo(host, port, *args, **kwargs):
        ip = "127.0.0.1" if host == "localhost" else host

        return [
            (
                socket.AF_INET6 if ":" in ip else socket.AF_INET,
                socket.SOCK_STREAM,
                6,
                "",
                (ip, port, 0, 0) if ":" in ip else (ip, port)
            )
        ]

    monkeypatch.setattr(socket, "getaddrinfo", mock_getaddrinfo)

    response = client.post(
        "/scan",
        json={"url": url}
    )

    assert response.status_code == 400
    assert "detail" in response.json()

def test_scan_handles_connection_failure(monkeypatch):

    def mock_safe_get(url):
        raise urllib3.exceptions.HTTPError(
            "Simulated connection failure"
        )

    monkeypatch.setattr(
        "backend.main.safe_get",
        mock_safe_get
    )

    response = client.post(
        "/scan",
        json={"url": "https://example.com"}
    )

    assert response.status_code == 502

    assert response.json()["detail"] == (
        "Unable to connect to the target API."
    )


def test_scan_valid_public_url(monkeypatch):

    def mock_safe_get(url):
        return {
            "status_code": 200,
            "headers": {
                "Content-Type": "application/json",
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
    assert response.json()["status_code"] == 200
    assert response.json()["security_analysis"]["security_score"] == 100
