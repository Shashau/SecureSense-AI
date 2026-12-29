
# Security Policy

## Supported Versions

SecureSense AI is currently under active development.

Security fixes are prioritized for the latest development version.

## Reporting a Vulnerability

We take security vulnerabilities seriously and encourage responsible disclosure.

If you discover a vulnerability:

- Do not disclose sensitive vulnerability details publicly.
- Do not exploit vulnerabilities against unauthorized systems.
- Report the issue privately to the project maintainers.
- Provide sufficient information to reproduce the issue safely.

Please include:

- Description of the vulnerability.
- Affected component or version.
- Steps to reproduce the issue.
- Potential security impact.
- Suggested mitigation, if available.

Use GitHub's private vulnerability reporting feature when available.

## Responsible Use

SecureSense AI is intended for educational purposes,
defensive security research, and authorized API security testing.

Users must obtain appropriate permission before scanning
systems they do not own.

## Security Measures

SecureSense AI currently implements:

- URL validation.
- SSRF mitigation.
- Private and loopback IP address restrictions.
- DNS rebinding mitigation.
- Redirect restrictions.
- HTTP request timeouts.
- TLS certificate verification for HTTPS.
- Controlled API error responses.
- Automated security regression tests.

## Security Limitations

SecureSense AI is under active development and does not
guarantee complete protection against all vulnerabilities.

Additional security controls and deployment hardening
may be required for production environments.

## Responsible Disclosure

We encourage researchers to coordinate disclosure with
the maintainers and allow reasonable time for investigation
and remediation.

Thank you for helping keep SecureSense AI secure.
