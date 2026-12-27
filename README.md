# Alicante Airport UI Test Automation (`aena.es`)

[![Playwright UI Tests & Allure Report](https://github.com/IlyaShstn/playwright-ui-tests/actions/workflows/ui-tests.yml/badge.svg)](https://github.com/IlyaShstn/playwright-ui-tests/actions/workflows/ui-tests.yml)
[![Allure Report](https://img.shields.io/badge/Allure%20Report-Live-brightgreen)](https://ilyashstn.github.io/playwright-ui-tests/)
[![Python](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/)
[![Playwright](https://img.shields.io/badge/Playwright-Sync%20API-45ba4b.svg)](https://playwright.dev/python/)
[![Pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC.svg)](https://docs.pytest.org/)

End-to-end UI test automation suite for the official Alicante–Elche Miguel Hernández Airport page on [aena.es](https://www.aena.es/en/alicante-elche-miguel-hernandez.html). Built with **Python**, **Pytest**, **Playwright (Sync API)**, **Page Object Model**, and **Allure Report**, with automated CI/CD execution and live report publishing via **GitHub Actions** and **GitHub Pages**.

> **Live Allure Report:** https://ilyashstn.github.io/playwright-ui-tests/

---

## Live Test Report

**[Open Allure Report](https://ilyashstn.github.io/playwright-ui-tests/)**

Every run on `main` publishes an updated interactive report to [https://ilyashstn.github.io/playwright-ui-tests/](https://ilyashstn.github.io/playwright-ui-tests/) with:
- Structured test grouping (`Feature` → `Story` → `Title`) and step-by-step execution logs
- Historical trends across CI runs (preserved via `gh-pages` history)
- Automatic full-page screenshots and page URLs attached on test failures

---

## Tech Stack

- **Language:** Python 3.12+
- **Browser Automation:** Playwright (Sync API, Chromium)
- **Test Runner:** Pytest
- **Design Pattern:** Page Object Model (POM) + reusable UI components
- **Configuration:** `pydantic-settings`
- **Reporting:** Allure (`allure-pytest` + Allure CLI)
- **CI/CD:** GitHub Actions → GitHub Pages

---

## Project Structure

```text
playwright-ui-tests/
├── .github/workflows/
│   └── ui-tests.yml                   # CI pipeline: pytest + Allure CLI + GitHub Pages deploy
├── config/                            # Environment and browser settings (pydantic-settings)
├── src/
│   ├── components/
│   │   └── header_component.py        # Shared header, logo, parking link & language switcher
│   └── pages/
│       ├── base_page.py               # Base actions & common Playwright wrappers
│       ├── airport_page.py            # Main Alicante airport page & live flight board
│       └── flight_info_page.py        # Flight Info search results & validation states
├── tests/
│   ├── conftest.py                    # Fixtures & pytest hook for Allure failure screenshots
│   ├── smoke/
│   │   ├── test_availability.py       # Page availability & cookie banner handling
│   │   └── test_flight_board_smoke.py # Arrivals tab load & dynamic flight search flow
│   └── functional/
│       ├── test_flight_board_functional.py  # Tab switching, row structure & origin search
│       ├── test_flight_info.py              # Context preservation, re-search & negative cases
│       └── test_navigation.py               # Header visibility, locale switch & reload stability
├── requirements.txt
└── README.md
```

---

## Test Coverage

### 1. Smoke Checks (`tests/smoke/`)
- **Availability & Cookies:** Opens the Alicante airport page without errors and handles the cookie consent banner (`Allow all`).
- **Live Flight Board:** Switches to the **Next Arrivals** tab, verifies `aria-selected="true"`, and confirms flight rows are rendered in the ARIA table.
- **Dynamic Flight Search Flow:** Reads a real flight number dynamically from the board (`[A-Z]{2,3}\d{3,4}`), submits it into the search form, and verifies redirection to `FlightInfoPage`.

### 2. Live Flight Board (`tests/functional/test_flight_board_functional.py`)
- **Two-way Tab Switching:** Switches between **Next Arrivals** and **Next Departures**, verifying tab state changes and table updates.
- **Row Data Structure:** Validates that the first non-empty flight row contains key fields and a valid flight code pattern.
- **Origin Search:** Searches arrivals by origin city (`Madrid`) and confirms redirection to `FlightInfoPage`.

### 3. Flight Info Search & Negative Cases (`tests/functional/test_flight_info.py`)
- **Navigation Context:** Confirms the search input remains enabled and ready after navigating from the main board.
- **In-Page Filtering:** Performs a repeat search inside `FlightInfoPage` and checks that the results summary updates.
- **Non-existent Flight (`ZZZ9999`):** Verifies client-side validation disables the `Search` button and no server error (`500 Internal Server Error`) occurs.
- **Empty Search Submission:** Ensures submitting an empty query keeps the page stable and the input usable.

### 4. Header, Navigation & Session Stability (`tests/functional/test_navigation.py`)
- **Header Elements:** Checks visibility of the header container, Aena logo, and parking link.
- **Localization:** Opens the language switcher and verifies access to the Spanish locale (`/es/`).
- **Session Stability:** Reloads the page (`page.reload()`) and verifies that cookies stay dismissed and the Arrivals board remains interactive.

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/IlyaShstn/playwright-ui-tests.git
cd playwright-ui-tests
```

### 2. Create a virtual environment and install dependencies
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
```

### 3. Run the tests
```bash
# Headless mode (same as CI)
HEADLESS=true python -m pytest -v

# Headed mode (with visible browser window)
HEADLESS=false python -m pytest -v

# Run tests and generate Allure results
HEADLESS=true python -m pytest -v --alluredir=allure-results
```

### 4. View the Allure report locally
```bash
# Requires Allure CLI (macOS: brew install allure)
allure serve allure-results
```

---

## CI/CD Pipeline

The GitHub Actions workflow (`.github/workflows/ui-tests.yml`) runs on every push/pull request to `main` and supports manual triggers (`workflow_dispatch`):

1. Installs Python dependencies and Chromium via Playwright.
2. Executes the full Pytest suite in `HEADLESS=true` mode with `--alluredir=allure-results`.
3. Installs Java & Allure CLI, restores previous history from `gh-pages`, and generates the HTML report (runs with `if: always()`, so failed tests still publish screenshots and logs).
4. Deploys the generated report to `https://ilyashstn.github.io/playwright-ui-tests/` (`gh-pages` branch) via `peaceiris/actions-gh-pages`.