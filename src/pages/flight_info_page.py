import re

from playwright.sync_api import Page, expect

from src.pages.base_page import BasePage


class FlightInfoPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.heading = self.page.get_by_role(
            "heading",
            name=re.compile(r"Welcome to Flightinfo", re.IGNORECASE),
        )
        self.flight_number_input = self.page.get_by_role(
            "textbox",
            name=re.compile(r"Flight No\. or Airline", re.IGNORECASE),
        )
        self.search_button = self.page.get_by_role(
            "button",
            name="Search",
            exact=True,
        )

    def should_be_loaded(self) -> None:
        expect(self.page).to_have_url(
            re.compile(r"flight-info|vuelos|infovuelos", re.IGNORECASE)
        )
        expect(self.heading).to_be_visible()
