
# SecureSense AI

[![CI](https://github.com/Shashau/SecureSense-AI/actions/workflows/ci.yml/badge.svg?branch=development)](https://github.com/Shashau/SecureSense-AI/actions/workflows/ci.yml)

A Python-based API security analysis and anomaly detection toolkit.

SecureSense AI helps developers identify common HTTP security
configuration issues and unusual API response behaviour through
an accessible web dashboard and REST API.

## Features

- HTTP security header analysis
- Security scoring and risk classification
- HTTPS detection
- Server information disclosure checks
- Response latency monitoring
- HTTP response anomaly detection
- Rule-based security recommendations
- URL validation and SSRF mitigation
- DNS rebinding mitigation
- HTTP redirect prevention
- Thread-safe API rate limiting
- Configurable CORS restrictions
- Sanitized API error responses
- URL length validation
- XSS-resistant dashboard rendering
- Dynamic security score indicators
- Automated Python and browser testing
- Automated dependency vulnerability auditing
- GitHub Actions continuous integration


## Technology Stack

- Python
- FastAPI
- Uvicorn
- urllib3
- HTML, CSS and JavaScript
- Pytest
- GitHub Actions

## Architecture

    Web Dashboard / API Client
               |
          FastAPI Backend
               |
          URL Validation
               |
        Secure HTTP Fetching
               |
         Security Analysis
               |
         Anomaly Detection
               |
      Security Recommendations

## Installation

Clone the repository:

    git clone https://github.com/Shashau/SecureSense-AI.git
    cd SecureSense-AI
    git checkout development

Create a virtual environment:

    python3 -m venv venv
    source venv/bin/activate

Install dependencies:

    python -m pip install -r requirements.txt


## Running Locally

Start the backend in the first terminal:

    CORS_ALLOWED_ORIGINS="http://127.0.0.1:8080,http://localhost:8080" python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000

Start the frontend in a second terminal:

    python3 -m http.server 8080 --bind 127.0.0.1 --directory frontend

Open the dashboard:

http://127.0.0.1:8080

Interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application status |
| POST | /scan | Analyse a target URL |
| GET | /docs | Interactive API documentation |

## Example Request

    curl -X POST http://127.0.0.1:8000/scan \
      -H "Content-Type: application/json" \
      -d '{"url":"https://example.com"}'

Only scan systems you own or have permission to test.

## Automated Testing

Install development dependencies:

    python -m pip install -r requirements-dev.txt

Run the test suite:

    python -m pytest -v

The current development version has 43 passing tests
covering security analysis, anomaly detection, API behaviour,
URL validation and secure HTTP fetching.

GitHub Actions runs automated tests across Python 3.12,
3.13 and 3.14.

## Security and Limitations

SecureSense AI implements defensive URL validation,
public IP address checks, connection pinning and redirect
prevention to reduce SSRF risks.

Security scores are heuristic and do not represent a
comprehensive vulnerability assessment.

The security recommendation engine is rule-based and does
not currently use machine learning or external AI models.

Production rate limiting, dependency auditing and additional
deployment hardening are planned.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before
submitting contributions.

Community guidelines are available in
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Security Reporting

Please follow the responsible disclosure guidelines in
[SECURITY.md](SECURITY.md).

## Roadmap

- [x] API security analysis
- [x] Anomaly detection
- [x] SSRF mitigation
- [x] Automated testing
- [x] GitHub Actions CI
- [x] Community documentation
- [ ] Dependency vulnerability auditing
- [ ] Production rate limiting
- [ ] Additional security hardening
- [ ] Stable release

## Project Maintainer

**Shashank H C**

Current sole maintainer of SecureSense AI.

GitHub: https://github.com/Shashau

## Acknowledgements

Thanks to Sharath VT and Chandana8634 for their
historical contributions during initial development.

## License

Licensing review is currently in progress.
No open-source license has been granted at this time.

## Disclaimer

This project is intended for educational purposes and
authorised security assessments.
