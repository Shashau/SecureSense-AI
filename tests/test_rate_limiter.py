
import pytest

from concurrent.futures import ThreadPoolExecutor
from security.rate_limiter import RateLimiter


def test_requests_within_limit():
    limiter = RateLimiter(max_requests=10)

    for _ in range(10):
        assert limiter.check("client-a") == (True, 0)


def test_request_limit_exceeded():
    limiter = RateLimiter(max_requests=2)

    limiter.check("client-a")
    limiter.check("client-a")

    allowed, retry_after = limiter.check("client-a")

    assert allowed is False
    assert 1 <= retry_after <= 60


def test_clients_are_independent():
    limiter = RateLimiter(max_requests=1)

    assert limiter.check("client-a") == (True, 0)
    assert limiter.check("client-a")[0] is False
    assert limiter.check("client-b") == (True, 0)


def test_window_expiration(monkeypatch):
    current_time = [100.0]

    monkeypatch.setattr(
        "security.rate_limiter.time.monotonic",
        lambda: current_time[0]
    )

    limiter = RateLimiter(
        max_requests=1,
        window_seconds=60
    )

    assert limiter.check("client-a") == (True, 0)

    current_time[0] = 130.0

    assert limiter.check("client-a") == (False, 30)

    current_time[0] = 160.0

    assert limiter.check("client-a") == (True, 0)


def test_client_storage_limit():
    limiter = RateLimiter(max_clients=2)

    assert limiter.check("client-a")[0] is True
    assert limiter.check("client-b")[0] is True
    assert limiter.check("client-c")[0] is False

    assert len(limiter.clients) == 2


def test_expired_clients_removed(monkeypatch):
    current_time = [100.0]

    monkeypatch.setattr(
        "security.rate_limiter.time.monotonic",
        lambda: current_time[0]
    )

    limiter = RateLimiter(
        max_clients=1,
        window_seconds=60
    )

    assert limiter.check("client-a")[0] is True

    current_time[0] = 160.0

    assert limiter.check("client-b")[0] is True
    assert "client-a" not in limiter.clients


def test_concurrent_requests():
    limiter = RateLimiter(max_requests=10)

    with ThreadPoolExecutor(max_workers=20) as executor:
        results = list(
            executor.map(
                lambda _: limiter.check("client-a"),
                range(50)
            )
        )

    allowed_count = sum(
        allowed for allowed, _ in results
    )

    assert allowed_count == 10


def test_invalid_configuration():
    with pytest.raises(ValueError):
        RateLimiter(max_requests=0)
