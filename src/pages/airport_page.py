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
            name=re.compile(r"accept|aceptar|agree", re.IGNORECASE),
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

