import re

import allure
from playwright.sync_api import Page

from src.pages.airport_page import AirportPage
from src.pages.flight_info_page import FlightInfoPage


@allure.feature("Live Flight Board")
@allure.story("Tab Switching")
@allure.title("Switch between Next Arrivals and Next Departures tabs")
def test_switch_between_departures_and_arrivals(page: Page) -> None:
    airport_page = AirportPage(page)

    with allure.step("Open Alicante airport page and accept cookies"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()

    with allure.step("Open Next Arrivals and verify table rows"):
        airport_page.open_arrivals_tab()
        airport_page.should_show_arrivals_tab_selected()
        airport_page.should_have_flight_rows()

    with allure.step("Switch to Next Departures and verify table rows"):
        airport_page.open_departures_tab()
        airport_page.should_show_departures_tab_selected()
        airport_page.should_have_flight_rows()


@allure.feature("Live Flight Board")
@allure.story("Table Structure")
@allure.title("First flight row contains valid flight number and key fields")
def test_first_flight_row_has_expected_structure(page: Page) -> None:
    airport_page = AirportPage(page)

    with allure.step("Open Alicante airport page and switch to Arrivals"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()
        airport_page.open_arrivals_tab()

    with allure.step("Extract non-empty cells from the first data row"):
        row_texts = airport_page.get_first_row_texts()
        assert len(row_texts) >= 3, f"Ожидали минимум 3 заполненные ячейки, получили: {row_texts}"

    with allure.step("Verify flight code matches [A-Z]{2,3}\\d{3,4} pattern"):
        flight_number_pattern = re.compile(r"^[A-Z]{2,3}\d{3,4}$")
        has_flight_number = any(flight_number_pattern.match(text) for text in row_texts)
        assert has_flight_number, f"В первой строке не найден номер рейса: {row_texts}"


@allure.feature("Live Flight Board")
@allure.story("Origin Search")
@allure.title("Search arrivals by origin city redirects to Flight Info page")
def test_search_arrivals_by_origin(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    with allure.step("Open Alicante airport page and switch to Arrivals"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()
        airport_page.open_arrivals_tab()

    with allure.step("Search arrivals from Madrid"):
        airport_page.search_arrivals_by_origin("Madrid")

    with allure.step("Verify Flight Info page is loaded"):
        flight_info_page.should_be_loaded()
