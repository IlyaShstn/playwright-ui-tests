# Alicante Airport UI Test Automation (`aena.es`)[span_0](start_span)[span_0](end_span)

[![Playwright UI Tests & Allure Report](https://github.com/IlyaShstn/playwright-ui-tests/actions/workflows/ui-tests.yml/badge.svg)](https://github.com/IlyaShstn/playwright-ui-tests/actions/workflows/ui-tests.yml)[span_1](start_span)[span_1](end_span)
[![Allure Report](https://img.shields.io/badge/Allure%20Report-Live-brightgreen)](https://ilyashstn.github.io/playwright-ui-tests/)[span_2](start_span)[span_2](end_span)
[![Python](https://img.shields.io/badge/Python-3.12%2B-blue.svg)](https://www.python.org/)[span_3](start_span)[span_3](end_span)
[![Playwright](https://img.shields.io/badge/Playwright-Sync%20API-45ba4b.svg)](https://playwright.dev/python/)[span_4](start_span)[span_4](end_span)
[![Pytest](https://img.shields.io/badge/Pytest-Testing-0A9EDC.svg)](https://docs.pytest.org/)[span_5](start_span)[span_5](end_span)

End-to-end UI test automation suite for the official Alicante–Elche Miguel Hernández Airport page on [aena.es](https://www.aena.es/en/alicante-elche-miguel-hernandez.html)[span_6](start_span)[span_6](end_span). Built with **Python**, **Pytest**, **Playwright (Sync API)**, **Page Object Model**, and **Allure Report**, with automated CI/CD execution and live report publishing via **GitHub Actions** and **GitHub Pages**[span_7](start_span)[span_7](end_span).

> **Live Allure Report:** https://ilyashstn.github.io/playwright-ui-tests/[span_8](start_span)[span_8](end_span)

---

## Business Value

Protects the core passenger flows on Alicante Airport's portal—live flight boards, search validation, localization, and parking navigation—reducing the risk of broken self-service journeys, support spikes, and lost ancillary revenue[span_9](start_span)[span_9](end_span). Automated CI runs with Allure failure screenshots and page URLs cut manual regression effort and speed up defect triage[span_10](start_span)[span_10](end_span).

---

## Live Test Report

**[Open Allure Report](https://ilyashstn.github.io/playwright-ui-tests/)**[span_11](start_span)[span_11](end_span)

Every run on `main` publishes an updated interactive report to [https://ilyashstn.github.io/playwright-ui-tests/](https://ilyashstn.github.io/playwright-ui-tests/) with[span_12](start_span)[span_12](end_span):
- Structured test grouping (`Feature` → `Story` → `Title`) and step-by-step execution logs[span_13](start_span)[span_13](end_span)
- Historical trends across CI runs (preserved via `gh-pages` history)[span_14](start_span)[span_14](end_span)
- Automatic full-page screenshots and page URLs attached on test failures[span_15](start_span)[span_15](end_span)

---

## Tech Stack

- **Language:** Python 3.12+[span_16](start_span)[span_16](end_span)
- **Browser Automation:** Playwright (Sync API, Chromium)[span_17](start_span)[span_17](end_span)
- **Test Runner:** Pytest[span_18](start_span)[span_18](end_span)
- **Design Pattern:** Page Object Model (POM) + reusable UI components[span_19](start_span)[span_19](end_span)
- **Configuration:** `pydantic-settings`[span_20](start_span)[span_20](end_span)
- **Reporting:** Allure (`allure-pytest` + Allure CLI)[span_21](start_span)[span_21](end_span)
- **CI/CD:** GitHub Actions → GitHub Pages[span_22](start_span)[span_22](end_span)
- **Containerization:** Docker, Docker Compose (`mcr.microsoft.com/playwright/python:v1.66.1-noble`)[span_23](start_span)[span_23](end_span)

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
├── .dockerignore
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Test Coverage

### 1. Smoke Checks (`tests/smoke/`)[span_24](start_span)[span_24](end_span)
- **Availability & Cookies:** Opens the Alicante airport page without errors and handles the cookie consent banner (`Allow all`)[span_25](start_span)[span_25](end_span).
- **Live Flight Board:** Switches to the **Next Arrivals** tab, verifies `aria-selected="true"`, and confirms flight rows are rendered in the ARIA table[span_26](start_span)[span_26](end_span).
- **Dynamic Flight Search Flow:** Reads a real flight number dynamically from the board (`[A-Z]{2,3}\d{3,4}`), submits it into the search form, and verifies redirection to `FlightInfoPage`[span_27](start_span)[span_27](end_span).

### 2. Live Flight Board (`tests/functional/test_flight_board_functional.py`)[span_28](start_span)[span_28](end_span)
- **Two-way Tab Switching:** Switches between **Next Arrivals** and **Next Departures**, verifying tab state changes and table updates[span_29](start_span)[span_29](end_span).
- **Row Data Structure:** Validates that the first non-empty flight row contains key fields and a valid flight code pattern[span_30](start_span)[span_30](end_span).
- **Origin Search:** Searches arrivals by origin city (`Madrid`) and confirms redirection to `FlightInfoPage`[span_31](start_span)[span_31](end_span).

### 3. Flight Info Search & Negative Cases (`tests/functional/test_flight_info.py`)[span_32](start_span)[span_32](end_span)
- **Navigation Context:** Confirms the search input remains enabled and ready after navigating from the main board[span_33](start_span)[span_33](end_span).
- **In-Page Filtering:** Performs a repeat search inside `FlightInfoPage` and checks that the results summary updates[span_34](start_span)[span_34](end_span).
- **Non-existent Flight (`ZZZ9999`):** Verifies client-side validation disables the `Search` button and no server error (`500 Internal Server Error`) occurs[span_35](start_span)[span_35](end_span).
- **Empty Search Submission:** Ensures submitting an empty query keeps the page stable and the input usable[span_36](start_span)[span_36](end_span).

### 4. Header, Navigation & Session Stability (`tests/functional/test_navigation.py`)[span_37](start_span)[span_37](end_span)
- **Header Elements:** Checks visibility of the header container, Aena logo, and parking link[span_38](start_span)[span_38](end_span).
- **Localization:** Opens the language switcher and verifies access to the Spanish locale (`/es/`)[span_39](start_span)[span_39](end_span).
- **Session Stability:** Reloads the page (`page.reload()`) and verifies that cookies stay dismissed and the Arrivals board remains interactive[span_40](start_span)[span_40](end_span).

---

## Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/IlyaShstn/playwright-ui-tests.git](https://github.com/IlyaShstn/playwright-ui-tests.git)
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
# Headless mode (same as CI, slow_mo=0)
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

### Run with Docker

You can run the full test suite in an isolated container without installing Python or browsers locally[span_41](start_span)[span_41](end_span):

```bash
docker compose up --build --abort-on-container-exit
```

- Uses `mcr.microsoft.com/playwright/python:v1.66.1-noble` with `init: true` and `ipc: host` for Chromium stability[span_42](start_span)[span_42](end_span).
- Mounts `./allure-results` to the host so you can inspect the report locally with `allure serve allure-results`[span_43](start_span)[span_43](end_span).

---

## CI/CD Pipeline

The GitHub Actions workflow (`.github/workflows/ui-tests.yml`) runs on every push/pull request to `main` and supports manual triggers (`workflow_dispatch`)[span_44](start_span)[span_44](end_span):

1. Installs Python dependencies and Chromium via Playwright[span_45](start_span)[span_45](end_span).
2. Executes the full Pytest suite in `HEADLESS=true` mode with `--alluredir=allure-results`[span_46](start_span)[span_46](end_span).
3. Installs Java & Allure CLI, restores previous history from `gh-pages`, and generates the HTML report (runs with `if: always()`, so failed tests still publish screenshots and logs)[span_47](start_span)[span_47](end_span).
4. Deploys the generated report to `https://ilyashstn.github.io/playwright-ui-tests/` (`gh-pages` branch) via `peaceiris/actions-gh-pages`[span_48](start_span)[span_48](end_span).
