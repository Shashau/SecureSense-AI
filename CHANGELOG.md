
# Changelog

All notable changes to SecureSense AI will be documented
in this file.

## [Unreleased]

### Added

- URL validation for HTTP and HTTPS targets.
- SSRF mitigation and secure HTTP request handling.
- Private, loopback, and non-public IP address restrictions.
- DNS rebinding mitigation.
- TLS certificate and hostname verification.
- HTTP connection and read timeouts.
- Automated security regression tests.
- GitHub Actions continuous integration.
- Python 3.12, 3.13, and 3.14 compatibility testing.
- CI build status badge.
- Contribution guidelines.
- Responsible vulnerability disclosure policy.
- Community Code of Conduct.
- Bug report and feature request templates.
- Pull request template.

### Changed

- Replaced unrestricted HTTP requests with validated
  HTTP connections.
- Improved API input validation and error handling.
- Increased automated test coverage from 15 to 43 tests.
- Replaced live HTTP requests in API tests with mocks.
- Improved DNS test reliability.
- Updated GitHub Actions to support Node.js 24.
- Separated development and runtime dependencies.

### Security

- Restricted access to internal and private network addresses.
- Disabled automatic HTTP redirect following.
- Restricted requests to standard HTTP and HTTPS ports.
- Blocked URLs containing embedded credentials.
- Prevented raw upstream connection errors from being
  exposed through API responses.

### Verified

- All 43 automated tests passed locally.
- GitHub Actions passed on Python 3.12, 3.13, and 3.14.
- Two consecutive CI workflow runs completed successfully.

### Known Limitations

- Additional production deployment hardening is required.
- API rate limiting is planned.
- Dependency vulnerability auditing is pending.
- A test-client dependency deprecation warning remains.
- Starlette TestClient emits an HTTPX deprecation warning.
  Migration to HTTPX2 is deferred pending package provenance,
  compatibility and security verification.
- All 63 Python tests and 14 browser tests currently pass.