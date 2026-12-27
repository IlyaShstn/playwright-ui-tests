from playwright.sync_api import Page, expect

from src.pages.airport_page import AirportPage
from src.pages.flight_info_page import FlightInfoPage


def test_flight_info_input_ready_after_navigation(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()
    airport_page.open_arrivals_tab()

    flight_number = airport_page.get_first_flight_number()
    airport_page.search_flight_by_number(flight_number)

    flight_info_page.should_be_loaded()
    flight_info_page.should_have_input_ready()


def test_search_inside_flight_info_page(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()
    airport_page.open_arrivals_tab()

    flight_number = airport_page.get_first_flight_number()
    airport_page.search_flight_by_number(flight_number)
    flight_info_page.should_be_loaded()

    flight_info_page.search_flight(flight_number)
    flight_info_page.should_show_results_summary()


def test_search_nonexistent_flight_number(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()
    airport_page.search_flight_by_number("ZZZ9999")

    flight_info_page.should_be_loaded()
    flight_info_page.flight_number_input.fill("ZZZ9999")
    flight_info_page.should_disable_search_button()
    flight_info_page.should_show_results_summary()
    expect(page.locator("body")).not_to_contain_text("500 Internal Server Error")


def test_submit_empty_search_on_flight_info(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()
    airport_page.search_flight_by_number("IBE1212")

    flight_info_page.should_be_loaded()
    flight_info_page.submit_empty_search()
    flight_info_page.should_be_loaded()
    flight_info_page.should_have_input_ready()
