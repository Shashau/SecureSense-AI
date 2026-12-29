import pytest

from security.rate_limiter import RateLimiter


@pytest.fixture(autouse=True)
def reset_rate_limiter(monkeypatch):

    monkeypatch.setattr(
        "backend.main.rate_limiter",
        RateLimiter(
            max_requests=10,
            window_seconds=60,
            max_clients=10000
        )
    )