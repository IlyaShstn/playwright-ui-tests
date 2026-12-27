import allure
from playwright.sync_api import Page

from src.pages.airport_page import AirportPage


@allure.feature("Smoke Checks")
@allure.story("Availability & Cookies")
@allure.title("Alicante airport page opens and cookie banner is handled")
def test_alicante_airport_page_opens(page: Page) -> None:
    airport_page = AirportPage(page)

    with allure.step("Open Alicante airport page"):
        airport_page.open_alicante()

    with allure.step("Accept cookie banner if displayed"):
        airport_page.accept_cookies_if_present()
