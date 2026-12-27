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
