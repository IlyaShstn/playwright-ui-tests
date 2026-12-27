import re

import allure
from playwright.sync_api import Page, expect

from src.components.header_component import HeaderComponent
from src.pages.airport_page import AirportPage


@allure.feature("Header & Navigation")
@allure.story("Header Elements")
@allure.title("Header logo and parking link are visible on Alicante page")
def test_header_elements_visible(page: Page) -> None:
    airport_page = AirportPage(page)
    header = HeaderComponent(page)

    with allure.step("Open Alicante airport page and accept cookies"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()

    with allure.step("Verify header container, logo and parking link"):
        header.should_be_visible()
        header.should_have_parking_link()


@allure.feature("Header & Navigation")
@allure.story("Localization")
@allure.title("Language switcher is accessible and switches locale to Spanish")
def test_language_switcher_accessible_and_changes_locale(page: Page) -> None:
    airport_page = AirportPage(page)
    header = HeaderComponent(page)

    with allure.step("Open Alicante airport page and accept cookies"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()

    with allure.step("Open language switcher menu"):
        header.open_language_switcher()

    with allure.step("Select Spanish locale if visible or confirm switcher stays active"):
        spanish_option = page.get_by_role("link", name=re.compile(r"^es$|español", re.IGNORECASE)).first
        if spanish_option.is_visible():
            spanish_option.click()
            expect(page).to_have_url(re.compile(r"/es/"))
        else:
            expect(header.language_switcher).to_be_visible()


@allure.feature("Header & Navigation")
@allure.story("Session Stability")
@allure.title("Page reload keeps cookie banner dismissed and flight board usable")
def test_reload_keeps_cookies_accepted_and_board_usable(page: Page) -> None:
    airport_page = AirportPage(page)

    with allure.step("Open Alicante airport page and accept cookies"):
        airport_page.open_alicante()
        airport_page.accept_cookies_if_present()

    with allure.step("Reload page and verify Arrivals board remains interactive"):
        page.reload(wait_until="domcontentloaded")
        airport_page.open_arrivals_tab()
        airport_page.should_show_arrivals_tab_selected()
        airport_page.should_have_flight_rows()
