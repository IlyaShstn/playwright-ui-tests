import re

from playwright.sync_api import Page

from src.pages.airport_page import AirportPage
from src.pages.flight_info_page import FlightInfoPage


def test_switch_between_departures_and_arrivals(page: Page) -> None:
    airport_page = AirportPage(page)
    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()

    airport_page.open_arrivals_tab()
    airport_page.should_show_arrivals_tab_selected()
    airport_page.should_have_flight_rows()

    airport_page.open_departures_tab()
    airport_page.should_show_departures_tab_selected()
    airport_page.should_have_flight_rows()


def test_first_flight_row_has_expected_structure(page: Page) -> None:
    airport_page = AirportPage(page)
    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()
    airport_page.open_arrivals_tab()

    row_texts = airport_page.get_first_row_texts()
    assert len(row_texts) >= 3, f"Ожидали минимум 3 заполненные ячейки, получили: {row_texts}"

    flight_number_pattern = re.compile(r"^[A-Z]{2,3}\d{3,4}$")
    has_flight_number = any(flight_number_pattern.match(text) for text in row_texts)
    assert has_flight_number, f"В первой строке не найден номер рейса: {row_texts}"


def test_search_arrivals_by_origin(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()
    airport_page.open_arrivals_tab()

    airport_page.search_arrivals_by_origin("Madrid")
    flight_info_page.should_be_loaded()
