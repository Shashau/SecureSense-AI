
import socket
import pytest
import urllib3

from unittest.mock import MagicMock
from security.safe_request import safe_get
from security.url_validator import URLValidationError


def dns_result(ip):
    return [
        (
            socket.AF_INET,
            socket.SOCK_STREAM,
            6,
            "",
            (ip, 443)
        )
    ]


def test_dns_rebinding_blocked(monkeypatch):
    results = iter([
        dns_result("93.184.216.34"),
        dns_result("127.0.0.1")
    ])

    monkeypatch.setattr(
        socket,
        "getaddrinfo",
        lambda *args, **kwargs: next(results)
    )

    pool = MagicMock()

    monkeypatch.setattr(
        urllib3,
        "HTTPSConnectionPool",
        pool
    )

    with pytest.raises(URLValidationError):
        safe_get("https://example.com")

    pool.assert_not_called()


def test_redirect_not_followed(monkeypatch):
    monkeypatch.setattr(
        socket,
        "getaddrinfo",
        lambda *args, **kwargs:
            dns_result("93.184.216.34")
    )

    pool = MagicMock()
    response = MagicMock()

    response.status = 302
    response.headers = {
        "Location": "http://127.0.0.1"
    }

    pool.request.return_value = response

    monkeypatch.setattr(
        urllib3,
        "HTTPSConnectionPool",
        lambda *args, **kwargs: pool
    )

    result = safe_get("https://example.com")

    assert result["status_code"] == 302

    pool.request.assert_called_once()

    assert pool.request.call_args.kwargs[
        "redirect"
    ] is False

    response.close.assert_called_once()
    pool.close.assert_called_once()


def test_connection_uses_validated_ip(monkeypatch):
    monkeypatch.setattr(
        socket,
        "getaddrinfo",
        lambda *args, **kwargs:
            dns_result("93.184.216.34")
    )

    pool_factory = MagicMock()
    pool = pool_factory.return_value

    pool.request.return_value.status = 200
    pool.request.return_value.headers = {}

    monkeypatch.setattr(
        urllib3,
        "HTTPSConnectionPool",
        pool_factory
    )

    safe_get("https://example.com")

    assert pool_factory.call_args.args[0] == (
        "93.184.216.34"
    )

    assert pool_factory.call_args.kwargs[
        "server_hostname"
    ] == "example.com"

    assert pool_factory.call_args.kwargs[
        "assert_hostname"
    ] == "example.com"
