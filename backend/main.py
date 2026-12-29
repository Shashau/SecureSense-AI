from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from urllib3._collections import HTTPHeaderDict
from fastapi import Depends
from threading import BoundedSemaphore
from security.auth import require_api_key
from security.body_limit import RequestBodyLimitMiddleware
import logging
import os
import time
import urllib3

from security.analyzer import (
    analyze_security_headers,
    check_https,
    check_server_disclosure
)

from security.anomaly import detect_anomaly
from security.ai_analysis import generate_security_insight
from security.safe_request import safe_get
from security.url_validator import URLValidationError
from security.rate_limiter import RateLimiter

logger = logging.getLogger(__name__)
rate_limiter = RateLimiter(max_requests=10, window_seconds=60,max_clients=10000)
scan_slots = BoundedSemaphore(5)

app = FastAPI(
    title="SecureSense AI",
    description="API Security & Anomaly Detection Platform",
    version="1.0.0"
)



allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "CORS_ALLOWED_ORIGINS",
        "https://securesense-ai-1.onrender.com"
    ).split(",")
    if origin.strip()
]
app.add_middleware(
    RequestBodyLimitMiddleware,
    max_bytes=16384
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-API-Key"],
    expose_headers=["Retry-After"],
    max_age=600
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={"detail": "Invalid scan request."}
    )


class APIRequest(BaseModel):
    url: str = Field(min_length=1, max_length=2048)


@app.get("/")
def home():
    return {
        "project": "SecureSense AI",
        "status": "running"
    }



@app.post(
    "/scan",
    dependencies=[Depends(require_api_key)]
)
def scan_api(data: APIRequest, request: Request):
    client_ip = (
        request.client.host
        if request.client
        else "unknown"
    )

    allowed, retry_after = rate_limiter.check(client_ip)

    if not allowed:
        raise HTTPException(
            status_code=429,
            detail="Too many scan requests. Please try again later.",
            headers={"Retry-After": str(retry_after)}
        )
    if not scan_slots.acquire(blocking=False):
        raise HTTPException(
            status_code=503,
            detail="Scan capacity reached. Try again later.",
            headers={"Retry-After": "5"}
        )
    start_time = time.perf_counter()

    try:
        result = safe_get(data.url)

        headers = HTTPHeaderDict(result["headers"])
        status_code = result["status_code"]

        security_analysis = analyze_security_headers(
            headers
        )

        https_analysis = check_https(data.url)

        server_analysis = check_server_disclosure(
            headers.get("server")
        )

        response_time = round(
            time.perf_counter() - start_time,
            3
        )

        anomaly_analysis = detect_anomaly(
            status_code,
            response_time
        )

        ai_analysis = generate_security_insight(
            security_analysis["security_score"],
            security_analysis["risk_level"],
            https_analysis["status"],
            security_analysis["findings"],
            anomaly_analysis["anomalies"]
        )

        return {
            "url": data.url,
            "status_code": status_code,
            "response_time": response_time,
            "content_type": headers.get("content-type"),
            "server": headers.get("server"),

            "security_headers": {
                "X-Content-Type-Options": headers.get(
                    "X-Content-Type-Options"
                ),
                "X-Frame-Options": headers.get(
                    "X-Frame-Options"
                ),
                "Content-Security-Policy": headers.get(
                    "Content-Security-Policy"
                )
            },

            "security_analysis": security_analysis,
            "https_analysis": https_analysis,
            "server_analysis": server_analysis,
            "anomaly_analysis": anomaly_analysis,
            "ai_analysis": ai_analysis
        }


    except URLValidationError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or restricted target URL."
        )

    except (urllib3.exceptions.HTTPError, OSError):
        raise HTTPException(
            status_code=502,
            detail="Unable to connect to the target API."
        )

    except Exception:
        logger.error("Unexpected scan processing error.")

        raise HTTPException(
            status_code=500,
            detail="An unexpected scan error occurred."
        )
    finally:
        scan_slots.release()