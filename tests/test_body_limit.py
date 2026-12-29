
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_oversized_request():
    response = client.post(
        "/scan",
        json={"url": "x" * 20000}
    )

    assert response.status_code == 413
    assert response.json()["detail"] == (
        "Request body too large."
    )


def test_small_request_allowed():
    response = client.post(
        "/scan",
        json={}
    )

    assert response.status_code == 422


def test_oversized_streamed_request():
    def chunks():
        yield b"x" * 10000
        yield b"x" * 10000

    response = client.post(
        "/scan",
        content=chunks(),
        headers={"Content-Type": "application/json"}
    )

    assert response.status_code == 413
