from playwright.sync_api import Page

from src.pages.airport_page import AirportPage


def test_alicante_page_opens(page: Page) -> None:
    airport_page = AirportPage(page)
    response = airport_page.open_alicante()

    assert response is not None
    assert response.status < 400, f"Unexpected status: {response.status}"

    airport_page.accept_cookies_if_present()
    airport_page.should_be_loaded()
