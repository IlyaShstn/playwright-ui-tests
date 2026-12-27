import re

from playwright.sync_api import Page, expect


class HeaderComponent:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.header = self.page.locator("header").first
        self.logo_link = self.page.get_by_role(
            "link",
            name=re.compile(r"aena", re.IGNORECASE),
        ).first
        self.language_switcher = self.page.get_by_role(
            "link",
            name=re.compile(r"Choose language|Idioma|es|en", re.IGNORECASE),
        ).first
        self.parking_link = self.page.get_by_role(
            "link",
            name=re.compile(r"parking", re.IGNORECASE),
        ).first

    def should_be_visible(self) -> None:
        expect(self.header).to_be_visible()
        expect(self.logo_link).to_be_visible()

    def should_have_parking_link(self) -> None:
        expect(self.parking_link).to_be_visible()

    def open_language_switcher(self) -> None:
        self.language_switcher.click()
