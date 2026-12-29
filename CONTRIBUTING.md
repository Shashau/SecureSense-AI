
# Contributing to SecureSense AI

Thank you for your interest in contributing to SecureSense AI!

We welcome bug reports, feature suggestions, documentation improvements, security improvements, and code contributions.

## Getting Started

1. Fork the repository.
2. Clone your fork.
3. Create a feature branch from development.
4. Set up your Python virtual environment.

```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements-dev.txt
```

## Running Tests

Run the automated test suite before submitting changes.

```bash
python -m pytest -v
```

Our CI workflow currently tests Python 3.12, 3.13, and 3.14.

## Contribution Guidelines

- Write clean and readable code.
- Add tests for new features and bug fixes.
- Keep changes focused and well documented.
- Do not commit credentials, API keys, or sensitive information.
- Use security scanning features only on authorized targets.
- Ensure all automated tests pass.

## Submitting a Pull Request

1. Commit your changes with a meaningful message.
2. Push your feature branch to your fork.
3. Open a pull request targeting the development branch.
4. Clearly describe your changes and testing results.
5. Address feedback from maintainers.

## Security Vulnerabilities

Please follow the responsible disclosure guidelines in SECURITY.md.

Do not publicly disclose sensitive vulnerability details before maintainers have had an opportunity to investigate.

Thank you for helping improve SecureSense AI!
