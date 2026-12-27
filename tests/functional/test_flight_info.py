import allure
from playwright.sync_api import Page, expect

from src.pages.airport_page import AirportPage
from src.pages.flight_info_page import FlightInfoPage


@allure.feature("Flight Info Search")
@allure.story("Navigation Context")
@allure.title("Search input stays enabled after redirecting from main board")
def test_flight_info_input_ready_after_navigation(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    with allure.step("Open Alicante airport page and accept cookies"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()

    with allure.step("Read a real flight number from Arrivals board"):
        airport_page.open_arrivals_tab()
        flight_number = airport_page.get_first_flight_number()

    with allure.step(f"Navigate to Flight Info with flight {flight_number}"):
        airport_page.search_flight_by_number(flight_number)
        flight_info_page.should_be_loaded()
        flight_info_page.should_have_input_ready()


@allure.feature("Flight Info Search")
@allure.story("In-Page Filtering")
@allure.title("Repeat flight search inside Flight Info page updates results summary")
def test_search_inside_flight_info_page(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    with allure.step("Open Alicante airport page and read first flight number"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()
        airport_page.open_arrivals_tab()
        flight_number = airport_page.get_first_flight_number()

    with allure.step("Open Flight Info page"):
        airport_page.search_flight_by_number(flight_number)
        flight_info_page.should_be_loaded()

    with allure.step(f"Search {flight_number} again inside Flight Info page"):
        flight_info_page.search_flight(flight_number)
        flight_info_page.should_show_results_summary()


@allure.feature("Flight Info Search")
@allure.story("Negative Cases")
@allure.title("Non-existent flight number disables Search button without server error")
def test_search_nonexistent_flight_number(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    with allure.step("Open Flight Info page via invalid flight query ZZZ9999"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()
        airport_page.search_flight_by_number("ZZZ9999")
        flight_info_page.should_be_loaded()

    with allure.step("Enter ZZZ9999 and verify Search button is disabled"):
        flight_info_page.flight_number_input.fill("ZZZ9999")
        flight_info_page.should_disable_search_button()

    with allure.step("Verify results summary stays visible with no 500 error"):
        flight_info_page.should_show_results_summary()
        expect(page.locator("body")).not_to_contain_text("500 Internal Server Error")


@allure.feature("Flight Info Search")
@allure.story("Negative Cases")
@allure.title("Empty search submission keeps Flight Info page stable")
def test_submit_empty_search_on_flight_info(page: Page) -> None:
    airport_page = AirportPage(page)
    flight_info_page = FlightInfoPage(page)

    with allure.step("Open Flight Info page"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()
        airport_page.search_flight_by_number("IBE1212")
        flight_info_page.should_be_loaded()

    with allure.step("Submit empty query and verify input remains usable"):
        flight_info_page.submit_empty_search()
        flight_info_page.should_be_loaded()
        flight_info_page.should_have_input_ready()
