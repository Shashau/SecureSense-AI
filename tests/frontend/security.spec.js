
const { test, expect } = require("@playwright/test");

test.beforeEach(async ({ page }) => {
    await page.goto("/");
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
        "https://securesense-ai.onrender.com/scan",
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
