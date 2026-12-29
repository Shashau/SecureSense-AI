
"""Rule-based security insights and recommendations."""


def generate_security_insight(
    security_score,
    risk_level,
    https_status,
    findings,
    anomalies
):
    insights = []
    recommendations = []

    summary = (
        f"The endpoint received a security header score of "
        f"{security_score}/100 with a {risk_level.lower()} "
        f"header-related risk rating."
    )

    if https_status != "Secure":
        recommendations.append(
            "Enable HTTPS to protect data in transit."
        )
    else:
        insights.append("The endpoint uses HTTPS.")

    for finding in findings:
        if finding.get("status") == "Missing":
            recommendation = finding.get("recommendation")

            if recommendation:
                recommendations.append(recommendation)

    anomaly_actions = {
        "Slow Response": "Investigate response latency.",
        "Server Error": "Review server logs and error handling.",
        "Rate Limit": "Respect the server's request limits.",
        "Redirect": "Review the endpoint's redirect configuration.",
        "Client Error": "Verify the endpoint and request parameters."
    }

    for anomaly in anomalies:
        category = anomaly.get("type")
        action = anomaly_actions.get(category)

        if action:
            recommendations.append(action)

    recommendations = list(dict.fromkeys(recommendations))

    if not recommendations:
        insights.append(
            "No additional issues were identified by these checks."
        )

    insights.extend(recommendations)

    return {
        "summary": summary,
        "insights": insights,
        "recommendation_count": len(recommendations)
    }
