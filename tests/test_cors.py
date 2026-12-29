
from fastapi.testclient import TestClient

from backend.main import app


client = TestClient(app)

ALLOWED_ORIGIN = "https://securesense-ai-1.onrender.com"
BLOCKED_ORIGIN = "https://untrusted.example"


def preflight(origin, method="POST", headers="content-type"):
    return client.options(
        "/scan",
        headers={
            "Origin": origin,
            "Access-Control-Request-Method": method,
            "Access-Control-Request-Headers": headers
        }
    )


def test_allowed_origin():
    response = preflight(ALLOWED_ORIGIN)

    assert response.status_code == 200
    assert response.headers[
        "access-control-allow-origin"
    ] == ALLOWED_ORIGIN


def test_unauthorized_origin():
    response = preflight(BLOCKED_ORIGIN)

    assert response.status_code == 400
    assert "access-control-allow-origin" not in response.headers


def test_credentials_disabled():
    response = preflight(ALLOWED_ORIGIN)

    assert response.status_code == 200
    assert "access-control-allow-credentials" not in response.headers


def test_disallowed_method():
    response = preflight(ALLOWED_ORIGIN, method="DELETE")

    assert response.status_code == 400


def test_disallowed_header():
    response = preflight(
        ALLOWED_ORIGIN,
        headers="x-unauthorized-header"
    )

    assert response.status_code == 400


def test_retry_after_header_exposed():
    response = client.get(
        "/",
        headers={"Origin": ALLOWED_ORIGIN}
    )

    assert response.status_code == 200

    exposed = response.headers[
        "access-control-expose-headers"
    ].lower()

    assert "retry-after" in exposed
