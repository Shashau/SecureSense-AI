
import pytest
from fastapi.testclient import TestClient
from security.rate_limiter import RateLimiter

TEST_API_KEY = "test-only-key-not-for-production-123456"


@pytest.fixture(autouse=True)
def reset_security_state(monkeypatch):
    monkeypatch.setenv(
        "SECURESENSE_API_KEY",
        TEST_API_KEY
    )

    monkeypatch.setattr(
        "backend.main.rate_limiter",
        RateLimiter(
            max_requests=10,
            window_seconds=60,
            max_clients=10000
        )
    )

    original_request = TestClient.request

    def authenticated_request(self, method, url, **kwargs):
        headers = dict(kwargs.pop("headers", {}) or {})

        if not any(
            name.lower() == "x-api-key"
            for name in headers
        ):
            headers["X-API-Key"] = TEST_API_KEY

        return original_request(
            self, method, url,
            headers=headers, **kwargs
        )

    monkeypatch.setattr(
        TestClient,
        "request",
        authenticated_request
    )
