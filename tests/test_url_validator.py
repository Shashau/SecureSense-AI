
import socket
import pytest

from security.url_validator import (
    validate_url,
    URLValidationError
)


def test_valid_https_url(monkeypatch):
    monkeypatch.setattr(
        socket,
        "getaddrinfo",
        lambda *args, **kwargs: [
            (
                socket.AF_INET,
                socket.SOCK_STREAM,
                6,
                "",
                ("93.184.216.34", 443)
            )
        ]
    )

    assert validate_url(
        "https://example.com"
    ) == "https://example.com"


@pytest.mark.parametrize("url", [
    "http://localhost",
    "http://127.0.0.1",
    "http://192.168.1.1",
    "http://10.0.0.1",
    "http://169.254.169.254",
    "http://[::1]",
    "ftp://example.com",
    "file:///etc/passwd",
    "https://user:password@example.com",
    "https://example.com:8080",
    "invalid-url",
    ""
])
def test_blocked_urls(url):
    with pytest.raises(URLValidationError):
        validate_url(url)
