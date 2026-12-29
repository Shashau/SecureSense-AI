
# Changelog

All notable changes to SecureSense AI will be documented
in this file.

## [Unreleased]

### Added

- URL validation and SSRF mitigation.
- DNS rebinding mitigation and connection pinning.
- TLS certificate and hostname verification.
- HTTP connection and read timeouts.
- Thread-safe, process-local API rate limiting.
- Configurable CORS restrictions.
- URL length validation.
- Sanitized API error responses.
- Safe DOM rendering to mitigate frontend XSS.
- Dynamic security score indicators.
- Automated Playwright browser tests.
- Automated Python and JavaScript dependency auditing.
- GitHub Actions CI across Python 3.12, 3.13 and 3.14.
- Scheduled dependency security auditing.
- Contribution and responsible disclosure guidelines.
- Community Code of Conduct.
- Issue and pull request templates.

### Changed

- Replaced unrestricted HTTP fetching with validated connections.
- Separated and pinned direct runtime and development dependencies.
- Rewrote security analysis and recommendation modules.
- Replaced live network calls in API tests with mocks.
- Improved DNS test reliability.
- Improved frontend error handling.
- Added local frontend and backend integration.
- Increased automated test count from 15 to 77.
- Updated project maintainer information.

### Security

- Restricted access to private and non-public IP addresses.
- Disabled automatic HTTP redirect following.
- Restricted requests to standard HTTP and HTTPS ports.
- Blocked URLs containing embedded credentials.
- Sanitized API validation and internal error responses.
- Restricted cross-origin requests.
- Added rate limiting and XSS regression tests.

### Verified

- 73 Python tests passed.
- 14 Playwright browser tests passed.
- All 91 automated tests passed locally.
- All five GitHub Actions jobs passed in run 52480189563.
- Dependency vulnerability audits passed.

### Known Limitations

- Production deployment hardening remains necessary.
- Rate limiting is process-local, not distributed.
- Security scores are heuristic.
- Security recommendations are rule-based.
- Automated tests do not guarantee complete security.
- Starlette TestClient emits an HTTPX deprecation warning.
- HTTPX2 migration is deferred pending verification.
- Licensing clearance remains pending.

## Additional Security Hardening

- Added API key authentication with secure comparison.
- Added fail-closed authentication configuration.
- Added process-local concurrent scan limits.
- Added request body size protection.
- Integrated frontend authentication.
- Verified 73 Python tests and 18 browser tests.
- Dependency audits found no known vulnerabilities.
