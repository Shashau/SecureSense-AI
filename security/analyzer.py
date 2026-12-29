
"""HTTP security header and transport analysis."""

from urllib.parse import urlsplit


HEADER_RULES = (
    (
        "X-Content-Type-Options",
        20,
        "Medium",
        "Configure X-Content-Type-Options: nosniff."
    ),
    (
        "X-Frame-Options",
        20,
        "Medium",
        "Configure X-Frame-Options: DENY or SAMEORIGIN."
    ),
    (
        "Content-Security-Policy",
        30,
        "High",
        "Define a restrictive Content-Security-Policy."
    ),
)


def analyze_security_headers(headers):
    normalized = {
        str(key).lower(): value
        for key, value in headers.items()
    }

    score = 100
    findings = []

    for header, penalty, severity, recommendation in HEADER_RULES:
        value = normalized.get(header.lower())
        present = bool(value and str(value).strip())

        if not present:
            score -= penalty

        findings.append({
            "header": header,
            "name": header,
            "value": value,
            "status": "Present" if present else "Missing",
            "severity": "Low" if present else severity,
            "recommendation": (
                "Review the header configuration."
                if present else recommendation
            )
        })

    if score >= 80:
        risk = "Low"
    elif score >= 50:
        risk = "Medium"
    else:
        risk = "High"

    return {
        "security_score": score,
        "risk_level": risk,
        "findings": findings
    }


def check_https(url):
    secure = urlsplit(url).scheme.lower() == "https"

    return {
        "status": "Secure" if secure else "Insecure",
        "message": (
            "The URL uses HTTPS."
            if secure else "The URL does not use HTTPS."
        ),
        "recommendation": (
            "Maintain valid TLS configuration."
            if secure else "Use HTTPS for encrypted communication."
        )
    }


def check_server_disclosure(server):
    disclosed = bool(server and str(server).strip())

    return {
        "status": "Detected" if disclosed else "Not Detected",
        "server": server,
        "recommendation": (
            "Avoid exposing unnecessary server information."
            if disclosed else "No Server header was observed."
        )
    }
