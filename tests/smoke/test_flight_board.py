from playwright.sync_api import Page

from src.pages.airport_page import AirportPage
from src.pages.flight_info_page import FlightInfoPage


def test_switch_to_arrivals_tab(page: Page) -> None:
    airport_page = AirportPage(page)
    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()

    airport_page.open_arrivals_tab()
    airport_page.should_show_arrivals_tab_selected()
    airport_page.should_have_flight_rows()


def test_search_flight_by_number(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()
    airport_page.open_arrivals_tab()

    flight_number = airport_page.get_first_flight_number()
    airport_page.search_flight_by_number(flight_number)

    flight_info_page.should_be_loaded()
