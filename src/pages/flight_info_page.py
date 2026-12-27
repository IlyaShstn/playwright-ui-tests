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
        self.search_button = self.page.locator(
            "button.button-round-primary",
            has_text="Search",
        )

        self.results_presentation = self.page.get_by_role(
            "region",
            name=re.compile(r"Presentacion Infovuelos", re.IGNORECASE),
        )


    def should_be_loaded(self) -> None:
        expect(self.page).to_have_url(
            re.compile(r"flight-info|vuelos|infovuelos", re.IGNORECASE)
        )
        expect(self.heading).to_be_visible()

    def search_flight(self, query: str) -> None:
        self.flight_number_input.fill(query)
        self.click(self.search_button)

    def submit_empty_search(self) -> None:
        self.flight_number_input.fill("")
        if self.search_button.is_enabled():
            self.click(self.search_button)


    def should_show_results_summary(self) -> None:
        expect(self.results_presentation).to_be_visible()

    def should_have_input_ready(self) -> None:
        expect(self.flight_number_input).to_be_visible()
        expect(self.flight_number_input).to_be_enabled()

    def should_disable_search_button(self) -> None:
        expect(self.search_button).to_be_disabled()
