
import os
import secrets

from fastapi import HTTPException, Security
from fastapi.security import APIKeyHeader


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)


def require_api_key(
    api_key: str | None = Security(api_key_header)
):
    expected_key = os.getenv("SECURESENSE_API_KEY", "")

    if len(expected_key) < 32:
        raise HTTPException(
            status_code=503,
            detail="Scan service is not configured."
        )

    if not api_key or not secrets.compare_digest(
        api_key.encode("utf-8"),
        expected_key.encode("utf-8")
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API key."
        )
