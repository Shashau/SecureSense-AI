
"use strict";


const isLocal = ["localhost", "127.0.0.1"].includes(
    window.location.hostname
);

const API_URL = isLocal
    ? "http://127.0.0.1:8000/scan"
    : "https://securesense-ai.onrender.com/scan";

const result = document.getElementById("result");
const apiKeyInput = document.getElementById("apiKeyInput");
const urlInput = document.getElementById("urlInput");
const scanButton = document.getElementById("scanButton");

// Safely create DOM elements without interpreting HTML.
function createElement(tag, className = "", text = "") {
    const element = document.createElement(tag);

    if (className) {
        element.className = className;
    }

    element.textContent = String(text ?? "");
    return element;
}

function showMessage(message, className = "") {
    result.replaceChildren(
        createElement("p", className, message)
    );
}

function addField(parent, label, value) {
    const paragraph = createElement("p");

    paragraph.append(
        createElement("strong", "", `${label}: `),
        document.createTextNode(String(value ?? "Not available"))
    );

    parent.appendChild(paragraph);
}

function createSection(title, className = "section") {
    const section = createElement("div", className);
    section.appendChild(createElement("h2", "", title));
    return section;
}

function createCard(title, value, valueClass = "value") {
    const card = createElement("div", "card");

    card.append(
        createElement("h3", "", title),
        createElement("div", valueClass, value)
    );

    return card;
}

function renderResults(data) {
    const dashboard = document.createDocumentFragment();

    const analysis = data.security_analysis;

    const rawScore = Number(analysis.security_score);

    const score = Number.isFinite(rawScore)
        ? Math.max(0, Math.min(100, rawScore))
        : 0;

    const risk = String(analysis.risk_level).toLowerCase();

    const allowedRisks = ["low", "medium", "high"];

    const riskClass = allowedRisks.includes(risk)
        ? `value risk-${risk}`
        : "value";

    // Summary cards
    const cards = createElement("div", "cards");

    const scoreCard = createCard(
        "🛡️ Security Score",
        `${score}/100`
    );

    const scoreBar = createElement("div", "score-bar");
    const scoreFill = createElement("div", "score-fill");

    scoreFill.style.width = `${score}%`;
    if (score >= 80) {
    scoreFill.classList.add("score-good");
} else if (score >= 50) {
    scoreFill.classList.add("score-medium");
} else {
    scoreFill.classList.add("score-poor");
}

    scoreBar.appendChild(scoreFill);
    scoreCard.appendChild(scoreBar);

    cards.append(
        scoreCard,
        createCard(
            "⚠️ Risk Level",
            analysis.risk_level,
            riskClass
        ),
        createCard(
            "🔒 HTTPS",
            data.https_analysis.status
        ),
        createCard(
            "⚡ Response Time",
            `${data.response_time}s`
        )
    );

    dashboard.appendChild(cards);

    // API information
    const apiInfo = createSection("📊 API Information");

    addField(apiInfo, "URL", data.url);
    addField(apiInfo, "Status Code", data.status_code);
    addField(apiInfo, "Content Type", data.content_type);
    addField(apiInfo, "Server", data.server || "Not disclosed");

    dashboard.appendChild(apiInfo);

    // Anomaly detection
    const anomalies = createSection("🚨 Anomaly Detection");

    if (data.anomaly_analysis.anomaly_detected) {
        for (const anomaly of data.anomaly_analysis.anomalies) {
            const item = createElement("div", "anomaly");

            item.append(
                createElement("strong", "", anomaly.type),
                createElement("p", "", anomaly.message),
                createElement(
                    "small",
                    "",
                    `Severity: ${anomaly.severity}`
                )
            );

            anomalies.appendChild(item);
        }
    } else {
        anomalies.appendChild(
            createElement(
                "p",
                "success",
                "✓ No anomalies detected"
            )
        );
    }

    dashboard.appendChild(anomalies);

    // Security findings
    const findings = createSection("🛡️ Security Findings");

    for (const finding of analysis.findings) {
        const item = createElement("div", "finding");

        item.appendChild(
            createElement(
                "div",
                "finding-title",
                `🛡️ ${finding.header}`
            )
        );

        const status = createElement("div", "finding-status");
        addField(status, "Status", finding.status);

        const severity = createElement("div", "finding-severity");
        addField(severity, "Severity", finding.severity);

        const recommendation = createElement(
            "div",
            "recommendation"
        );

        addField(
            recommendation,
            "💡 Recommendation",
            finding.recommendation
        );

        item.append(status, severity, recommendation);
        findings.appendChild(item);
    }

    dashboard.appendChild(findings);

    // Rule-based security insights
    const insights = createSection(
        "🤖 AI Security Insight",
        "section ai-section"
    );

    insights.append(
        createElement(
            "div",
            "ai-summary",
            data.ai_analysis.summary
        ),
        createElement("h3", "", "🔎 Analysis")
    );

    for (const insight of data.ai_analysis.insights) {
        insights.appendChild(
            createElement("div", "ai-insight", insight)
        );
    }

    addField(
        insights,
        "Recommendations",
        data.ai_analysis.recommendation_count
    );

    dashboard.appendChild(insights);

    result.replaceChildren(dashboard);
}

async function scanAPI() {
    const url = urlInput.value.trim();

    if (!url) {
        showMessage("Please enter an API URL.", "warning");
        return;
    }

    try {
        const parsedURL = new URL(url);

        if (!["http:", "https:"].includes(parsedURL.protocol)) {
            throw new Error("Unsupported protocol");
        }
    } catch {
        showMessage("Enter a valid HTTP or HTTPS URL.", "warning");
        return;
    }
const apiKey = apiKeyInput.value.trim();

if (!apiKey) {
    showMessage("Please enter your API key.", "warning");
    return;
}
    scanButton.disabled = true;
    showMessage("Scanning...");

    const controller = new AbortController();

    const timeout = setTimeout(
        () => controller.abort(),
        30000
    );

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
    "Content-Type": "application/json",
    "X-API-Key": apiKey
},
            body: JSON.stringify({ url }),
            signal: controller.signal
        });

        if (!response.ok) {
            const messages = {
                400: "Invalid or restricted target URL.",
                422: "Invalid scan request.",
                429: "Too many requests. Please try again later.",
                401: "Invalid or missing API key.",
503: "Scan service unavailable. Please try again later.",
                502: "Unable to connect to the target API."
            };

            showMessage(
                messages[response.status] || "Scan failed. Please try again.",
                "danger"
            );

            return;
        }

        const data = await response.json();
        renderResults(data);

    } catch (error) {
        if (error.name === "AbortError") {
            showMessage("Scan timed out. Please try again.", "danger");
        } else {
            showMessage("Unable to complete the scan.", "danger");
        }
    } finally {
        clearTimeout(timeout);
        scanButton.disabled = false;
    }
}

scanButton.addEventListener("click", scanAPI);

urlInput.addEventListener("keydown", (event) => {
    if (event.key === "Enter" && !scanButton.disabled) {
        scanAPI();
    }
});
