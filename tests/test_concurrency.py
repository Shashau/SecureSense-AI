
from threading import BoundedSemaphore

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_scan_capacity_exhausted(monkeypatch):
    slots = BoundedSemaphore(1)
    slots.acquire()

    monkeypatch.setattr(
        "backend.main.scan_slots", slots
    )

    def unexpected_scan(url):
        raise AssertionError("Scan should not run")

    monkeypatch.setattr(
        "backend.main.safe_get", unexpected_scan
    )

    try:
        response = client.post(
            "/scan",
            json={"url": "https://example.com"}
        )

        assert response.status_code == 503
        assert response.headers["Retry-After"] == "5"
    finally:
        slots.release()


def test_slot_released_after_failure(monkeypatch):
    slots = BoundedSemaphore(1)

    monkeypatch.setattr(
        "backend.main.scan_slots", slots
    )

    def failed_scan(url):
        raise OSError("Connection failed")

    monkeypatch.setattr(
        "backend.main.safe_get", failed_scan
    )

    response = client.post(
        "/scan",
        json={"url": "https://example.com"}
    )

    assert response.status_code == 502
    assert slots.acquire(blocking=False)
    slots.release()
