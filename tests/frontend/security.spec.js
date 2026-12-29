
const { test, expect } = require("@playwright/test");

test.beforeEach(async ({ page }) => {
    await page.goto("/");
    await page.locator("#apiKeyInput").fill(
        "test-only-key-not-for-production-123456"
    );
});

test("dashboard loads correctly", async ({ page }) => {
    await expect(page).toHaveTitle("SecureSense AI");

    await expect(
        page.getByRole("button", { name: "Scan API" })
    ).toBeVisible();

    await expect(
        page.getByText("Ready to Scan")
    ).toBeVisible();
});

test("empty URL is rejected", async ({ page }) => {
    await page.locator("#scanButton").click();

    await expect(page.locator("#result")).toContainText(
        "Please enter an API URL."
    );
});

test("invalid URL is rejected", async ({ page }) => {
    await page.locator("#urlInput").fill("invalid-url");
    await page.locator("#scanButton").click();

    await expect(page.locator("#result")).toContainText(
        "Enter a valid HTTP or HTTPS URL."
    );
});

test("untrusted API response cannot inject HTML", async ({ page }) => {
    const payload =
        '<img src=x onerror="window.xssExecuted=true">';

    await page.evaluate(() => {
        window.xssExecuted = false;
    });

    await page.route(
        "http://127.0.0.1:8000/scan",
        async route => {
            await route.fulfill({
                status: 200,
                headers: {
                    "access-control-allow-origin": "*"
                },
                json: {
                    url: payload,
                    status_code: 200,
                    response_time: 0.25,
                    content_type: payload,
                    server: payload,

                    security_analysis: {
                        security_score: 80,
                        risk_level: "Low",
                        findings: [{
                            header: payload,
                            status: payload,
                            severity: payload,
                            recommendation: payload
                        }]
                    },

                    https_analysis: {
                        status: "Secure"
                    },

                    anomaly_analysis: {
                        anomaly_detected: true,
                        anomalies: [{
                            type: payload,
                            message: payload,
                            severity: payload
                        }]
                    },

                    ai_analysis: {
                        summary: payload,
                        insights: [payload],
                        recommendation_count: 1
                    }
                }
            });
        }
    );

    await page.locator("#urlInput").fill(
        "https://example.com"
    );

    await page.locator("#scanButton").click();

    await expect(page.locator("#result .card")).toHaveCount(4);

    await expect(page.locator("#result")).toContainText(payload);

    await expect(page.locator("#result img")).toHaveCount(0);

    expect(
        await page.evaluate(() => window.xssExecuted)
    ).toBe(false);
});

const errorCases = [
    [400, "Invalid or restricted target URL."],
    [422, "Invalid scan request."],
    [429, "Too many requests. Please try again later."],
    [502, "Unable to connect to the target API."],
    [401, "Invalid or missing API key."],
[503, "Scan service unavailable. Please try again later."],
    [500, "Scan failed. Please try again."]
];

for (const [status, message] of errorCases) {
    test(`handles HTTP ${status} safely`, async ({ page }) => {
        await page.route(
            "http://127.0.0.1:8000/scan",
            async route => {
                await route.fulfill({
                    status,
                    headers: {
                        "access-control-allow-origin": "*"
                    },
                    json: {
                        detail: "Sensitive internal error"
                    }
                });
            }
        );

        await page.locator("#urlInput").fill(
            "https://example.com"
        );

        await page.locator("#scanButton").click();

        await expect(page.locator("#result"))
            .toContainText(message);

        await expect(page.locator("#result"))
            .not.toContainText("Sensitive internal error");

        await expect(page.locator("#scanButton"))
            .toBeEnabled();
    });
}

test("handles malformed JSON safely", async ({ page }) => {
    await page.route(
        "http://127.0.0.1:8000/scan",
        async route => {
            await route.fulfill({
                status: 200,
                headers: {
                    "access-control-allow-origin": "*",
                    "content-type": "application/json"
                },
                body: "{invalid JSON"
            });
        }
    );

    await page.locator("#urlInput").fill("https://example.com");
    await page.locator("#scanButton").click();

    await expect(page.locator("#result"))
        .toContainText("Unable to complete the scan.");

    await expect(page.locator("#scanButton"))
        .toBeEnabled();
});


test("handles incomplete API response safely", async ({ page }) => {
    await page.route(
        "http://127.0.0.1:8000/scan",
        async route => {
            await route.fulfill({
                status: 200,
                headers: {
                    "access-control-allow-origin": "*"
                },
                json: {}
            });
        }
    );

    await page.locator("#urlInput").fill("https://example.com");
    await page.locator("#scanButton").click();

    await expect(page.locator("#result"))
        .toContainText("Unable to complete the scan.");

    await expect(page.locator("#scanButton"))
        .toBeEnabled();
});

const scoreCases = [
    [100, "Low", "score-good", "rgb(34, 197, 94)"],
    [60, "Medium", "score-medium", "rgb(245, 158, 11)"],
    [30, "High", "score-poor", "rgb(239, 68, 68)"]
];

for (const [score, risk, className, color] of scoreCases) {
    test(`displays correct colour for score ${score}`, async ({ page }) => {
        await page.route(
            "http://127.0.0.1:8000/scan",
            async route => {
                await route.fulfill({
                    status: 200,
                    headers: {
                        "access-control-allow-origin": "*"
                    },
                    json: {
                        url: "https://example.com",
                        status_code: 200,
                        response_time: 0.25,
                        content_type: "application/json",
                        server: null,
                        security_analysis: {
                            security_score: score,
                            risk_level: risk,
                            findings: []
                        },
                        https_analysis: {
                            status: "Secure"
                        },
                        anomaly_analysis: {
                            anomaly_detected: false,
                            anomalies: []
                        },
                        ai_analysis: {
                            summary: "Test response",
                            insights: [],
                            recommendation_count: 0
                        }
                    }
                });
            }
        );

        await page.locator("#urlInput").fill("https://example.com");
        await page.locator("#scanButton").click();

        const scoreBar = page.locator(".score-fill");

        await expect(scoreBar)
            .toHaveClass(`score-fill ${className}`);

        await expect(scoreBar)
            .toHaveCSS("background-color", color);
    });
}

test("missing API key is rejected", async ({ page }) => {
    await page.locator("#apiKeyInput").clear();
    await page.locator("#urlInput").fill("https://example.com");
    await page.locator("#scanButton").click();

    await expect(page.locator("#result"))
        .toContainText("Please enter your API key.");
});

test("API key is transmitted securely", async ({ page }) => {
    let receivedKey;

    await page.route(
        "http://127.0.0.1:8000/scan",
        async route => {
            receivedKey = route.request().headers()["x-api-key"];

            await route.fulfill({
                status: 401,
                json: { detail: "Unauthorized" }
            });
        }
    );

    await page.locator("#urlInput").fill("https://example.com");
    await page.locator("#scanButton").click();

    await expect(page.locator("#result"))
        .toContainText("Invalid or missing API key.");

    expect(receivedKey)
        .toBe("test-only-key-not-for-production-123456");

    expect(await page.evaluate(() => ({
        local: JSON.stringify(localStorage),
        session: JSON.stringify(sessionStorage)
    }))).toEqual({ local: "{}", session: "{}" });
});
