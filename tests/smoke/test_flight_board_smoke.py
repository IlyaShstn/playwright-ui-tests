import allure
from playwright.sync_api import Page

from src.pages.airport_page import AirportPage
from src.pages.flight_info_page import FlightInfoPage


@allure.feature("Smoke Checks")
@allure.story("Live Flight Board")
@allure.title("Arrivals tab activates and displays flight rows")
def test_switch_to_arrivals_tab(page: Page) -> None:
    airport_page = AirportPage(page)

    with allure.step("Open Alicante airport page and accept cookies"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()

    with allure.step("Switch to Next Arrivals tab"):
        airport_page.open_arrivals_tab()
        airport_page.should_show_arrivals_tab_selected()

    with allure.step("Verify flight rows are rendered in the table"):
        airport_page.should_have_flight_rows()


@allure.feature("Smoke Checks")
@allure.story("Flight Search Flow")
@allure.title("Dynamic flight number search redirects to Flight Info page")
def test_search_flight_by_number(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    with allure.step("Open Alicante airport page and accept cookies"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()

    with allure.step("Read the first real flight number from Arrivals board"):
        airport_page.open_arrivals_tab()
        flight_number = airport_page.get_first_flight_number()

    with allure.step(f"Search flight {flight_number} and verify Flight Info page loads"):
        airport_page.search_flight_by_number(flight_number)
        flight_info_page.should_be_loaded()
