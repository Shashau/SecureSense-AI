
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


## Environment Configuration

SecureSense AI supports environment-based CORS configuration.

Copy the example configuration:

    cp .env.example .env

Load the configuration in Bash or Zsh:

    set -a
    source .env
    set +a

Start the backend:

    python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000

### Configuration Settings

| Setting | Description |
|---------|-------------|
| CORS_ALLOWED_ORIGINS | Comma-separated allowed frontend origins |

### Current Rate Limiting Defaults

- Maximum requests per client: 10
- Time window: 60 seconds
- Maximum tracked clients: 10,000
- Storage: Process-local memory

Rate limiting settings are currently configured in
backend/main.py.

Never commit environment files containing credentials.
Production deployments should explicitly configure
trusted frontend origins.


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

Install Python development dependencies:

    python -m pip install -r requirements-dev.txt

Run Python tests:

    python -m pytest -v

Install frontend development dependencies using Node.js 24:

    npm ci
    npx playwright install chromium

Run browser tests:

    npm test

### Verified Test Status

| Test Suite | Passing Tests |
|------------|--------------:|
| Python tests | 73 |
| Playwright browser tests | 18 |
| Total | 91 |

GitHub Actions verifies:

- Python 3.12 compatibility
- Python 3.13 compatibility
- Python 3.14 compatibility
- Python dependency vulnerability auditing
- Frontend security testing and dependency auditing

All five jobs passed in CI run 52480189563.



## Security and Limitations

SecureSense AI implements defensive security measures
including URL validation, public IP address checks,
connection pinning, TLS verification, redirect prevention,
rate limiting, restricted CORS and safe DOM rendering.

### Current Limitations

- Security scores are heuristic and do not represent
  comprehensive vulnerability assessments.
- Security recommendations are rule-based and do not
  currently use machine learning or external AI models.
- Rate limiting is process-local and is not distributed.
- Deployment-level network restrictions and additional
  production hardening are required.
- Automated tests do not guarantee complete security.
- HTTPX migration is deferred pending dependency verification.
- Licensing clearance is pending.

Only scan systems you own or have explicit permission to test.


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
- [x] Automated Python testing
- [x] GitHub Actions CI
- [x] Community documentation
- [x] Dependency vulnerability auditing
- [x] Frontend XSS mitigation
- [x] Automated browser testing
- [x] Process-local API rate limiting
- [x] CORS hardening
- [x] Sanitized API error handling
- [ ] Licensing clearance
- [ ] Production deployment hardening
- [ ] Distributed rate limiting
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

## API Authentication and Resource Protection

- API scans require a valid X-API-Key header.
- Configure SECURESENSE_API_KEY in your private environment.
- The service rejects scans when the key is not configured.
- The frontend accepts the key through a password input.
- API keys are not stored in browser localStorage or sessionStorage.
- A maximum of five concurrent scans is allowed per process.
- Scan request bodies are limited to 16 KB.
- Production connections must use HTTPS.

Never commit your actual API key or .env file.
