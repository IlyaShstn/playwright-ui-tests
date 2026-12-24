from playwright.sync_api import Locator, Page, Response, expect


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, path: str = "") -> Response | None:
        return self.page.goto(path, wait_until="domcontentloaded")

    def click(self, locator: Locator) -> None:
        locator.click()

    def fill(self, locator: Locator, value: str) -> None:
        locator.fill(value)

    def should_have_url_containing(self, text: str) -> None:
        expect(self.page).to_have_url(f"*{text}*")


