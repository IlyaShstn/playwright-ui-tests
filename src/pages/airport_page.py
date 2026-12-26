import re

from playwright.sync_api import Page, Response, TimeoutError as PlaywrightTimeoutError, expect



from config.settings import settings
from src.pages.base_page import BasePage


class AirportPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.main_heading = page.locator("h1").first
        self.accept_cookies_btn = page.get_by_role(
            "button",
            name=re.compile(r"allow|accept|aceptar|agree", re.IGNORECASE),
        )
        self.departures_tab = page.get_by_role(
            "tab",
            name=re.compile(r"Next Departures", re.IGNORECASE),
        )
        self.arrivals_tab = page.get_by_role(
            "tab",
            name=re.compile(r"Next Arrivals", re.IGNORECASE),
        )
        self.flight_rows = self.page.get_by_role("table").get_by_role("row")
        self.flight_number_input = self.page.get_by_role(
            "textbox",
            name=re.compile(r"IBE1212", re.IGNORECASE),
        )
        self.search_flight_button = self.page.get_by_role(
            "button",
            name=re.compile(r"Search Flight No", re.IGNORECASE),
        )


    def open_alicante(self) -> Response | None:
        return self.open(settings.airport_path)

    def accept_cookies_if_present(self) -> None:
        try:
            self.accept_cookies_btn.first.wait_for(state="visible", timeout=5_000)
            self.click(self.accept_cookies_btn.first)
        except PlaywrightTimeoutError:
            pass

    def should_be_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"alicante-elche", re.IGNORECASE))
        expect(self.page).to_have_title(re.compile(r"Alicante", re.IGNORECASE))
        expect(self.main_heading).to_be_visible()

    def open_departures_tab(self) -> None:
        self.click(self.departures_tab)

    def open_arrivals_tab(self) -> None:
        self.click(self.arrivals_tab)

    def should_show_arrivals_tab_selected(self) -> None:
        expect(self.arrivals_tab).to_have_attribute("aria-selected", "true")

    def should_have_flight_rows(self) -> None:
        expect(self.flight_rows.first).to_be_visible()

    def search_flight_by_number(self, flight_number: str) -> None:
        self.flight_number_input.fill(flight_number)
        self.click(self.search_flight_button)

    def should_show_search_results_page(self) -> None:
        expect(self.page).to_have_url(
            re.compile(r"flight-info|vuelos|infovuelos", re.IGNORECASE)
        )
        expect(
            self.page.get_by_role("heading", name=re.compile(r"Welcome to Flightinfo", re.IGNORECASE))
        ).to_be_visible()

