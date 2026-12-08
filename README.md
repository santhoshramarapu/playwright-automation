# Playwright Automation

This project demonstrates a small Playwright-based automation framework using a page object model (POM) and a minimal pytest setup.

## Architecture

- `conftest.py`: browser fixture and browser bootstrap
- `tests/`: end-to-end and API tests
- `pom/`: page object classes for UI flows
- `utils/`: reusable helpers such as API clients and loggers
- `config/`: environment settings and runtime config

## Stack

- Python 3.12+
- Pytest
- Playwright
- pytest-html

## Setup

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Run tests

```bash
pytest -q
```

## Notes

- Tests are separated into UI and API suites using pytest markers.
- Page objects are meant to encapsulate selectors and user actions.
- Configuration values can be provided either via environment variables or `config/qa.env`.
