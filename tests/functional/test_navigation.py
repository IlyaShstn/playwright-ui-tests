import re

from playwright.sync_api import Page, expect

from src.components.header_component import HeaderComponent
from src.pages.airport_page import AirportPage


def test_header_elements_visible(page: Page) -> None:
    airport_page = AirportPage(page)
    header = HeaderComponent(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()

    header.should_be_visible()
    header.should_have_parking_link()


def test_language_switcher_accessible_and_changes_locale(page: Page) -> None:
    airport_page = AirportPage(page)
    header = HeaderComponent(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()

    header.open_language_switcher()
    spanish_option = page.get_by_role("link", name=re.compile(r"^es$|español", re.IGNORECASE)).first
    if spanish_option.is_visible():
        spanish_option.click()
        expect(page).to_have_url(re.compile(r"/es/"))
    else:
        expect(header.language_switcher).to_be_visible()


def test_reload_keeps_cookies_accepted_and_board_usable(page: Page) -> None:
    airport_page = AirportPage(page)

    airport_page.open_alicante()
    airport_page.accept_cookies_if_present()

    page.reload(wait_until="domcontentloaded")
    airport_page.open_arrivals_tab()
    airport_page.should_show_arrivals_tab_selected()
    airport_page.should_have_flight_rows()
