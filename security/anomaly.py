
"""Rule-based HTTP response anomaly detection."""

SLOW_RESPONSE_THRESHOLD = 2.0


def detect_anomaly(status_code, response_time):
    anomalies = []

    def add_anomaly(category, message, severity):
        anomalies.append({
            "type": category,
            "message": message,
            "severity": severity
        })

    if response_time > SLOW_RESPONSE_THRESHOLD:
        add_anomaly(
            "Slow Response",
            f"Response took {response_time:.3f} seconds.",
            "Medium"
        )

    if 500 <= status_code < 600:
        add_anomaly(
            "Server Error",
            f"The server returned HTTP {status_code}.",
            "High"
        )

    elif status_code == 429:
        add_anomaly(
            "Rate Limit",
            "The server is limiting request frequency.",
            "Medium"
        )

    elif 300 <= status_code < 400:
        add_anomaly(
            "Redirect",
            f"The server returned HTTP {status_code}.",
            "Low"
        )

    elif 400 <= status_code < 500:
        add_anomaly(
            "Client Error",
            f"The request returned HTTP {status_code}.",
            "Medium"
        )

    return {
        "anomaly_detected": bool(anomalies),
        "anomalies": anomalies
    }
