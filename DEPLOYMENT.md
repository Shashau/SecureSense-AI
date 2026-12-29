
# Secure Deployment Guidelines

SecureSense AI is currently under active development.

## Implemented Security Controls

- URL validation and SSRF mitigation.
- DNS resolution and public IP verification.
- Connection pinning.
- TLS certificate and hostname verification.
- HTTP redirect prevention.
- Connection and read timeouts.
- Thread-safe API rate limiting.
- Configurable CORS restrictions.
- Sanitized API error responses.
- Safe frontend DOM rendering.
- Automated dependency vulnerability auditing.

## Production Deployment Checklist

- [ ] Enable API authentication.
- [ ] Configure trusted frontend origins.
- [ ] Enforce HTTPS.
- [ ] Configure outbound network restrictions.
- [ ] Implement distributed rate limiting.
- [ ] Configure request body size limits.
- [ ] Configure global concurrency limits.
- [ ] Configure trusted reverse proxies.
- [ ] Enable security monitoring.
- [ ] Establish a security incident response process.
- [ ] Complete deployment security testing.

## Rate Limiting

The current rate limiter allows 10 requests per client
within a 60-second window.

It supports a maximum of 10,000 tracked clients.

Rate limiting is process-local and resets when the
application restarts.

Distributed deployments require shared rate limiting.

## Network Security

Application-level SSRF mitigation should be supported
by deployment-level outbound network restrictions.

Access to internal networks, cloud metadata services
and restricted destinations must be blocked.

## Deployment Status

The development branch contains security improvements
that may not yet be available in deployed versions.

Public scanning services should remain restricted until
deployment security requirements have been verified.

## Responsible Use

Only scan systems you own or have explicit permission
to test.

SecureSense AI does not guarantee complete protection
against all security vulnerabilities.

## Deployment Status — December 29, 2026

- The legacy Render backend has been suspended.
- Previously deployed commit: 2e7c2bd.
- Latest security improvements remain on the development branch.
- Final regression testing passed all 77 automated tests.
- All five CI jobs passed.
- Public API scanning is temporarily unavailable.
- Redeployment is pending security and licensing review.

## Application Security Update

The development branch now implements API authentication,
a 16 KB scan request body limit, and a five-scan
concurrency limit per process.

All 91 automated tests passed locally.

Production configuration and deployment-level enforcement
remain pending. The legacy backend remains suspended.
