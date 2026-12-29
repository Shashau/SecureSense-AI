
const { defineConfig } = require("@playwright/test");

module.exports = defineConfig({
    testDir: "./tests/frontend",
    testMatch: "**/*.spec.js",

    use: {
        baseURL: "http://127.0.0.1:8080",
        browserName: "chromium",
        headless: true
    },

    webServer: {
        command: "python3 -m http.server 8080 --bind 127.0.0.1 --directory frontend",
        url: "http://127.0.0.1:8080",
        reuseExistingServer: !process.env.CI,
        timeout: 30000
    },

    reporter: "list"
});
