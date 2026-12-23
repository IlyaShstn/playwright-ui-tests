from collections.abc import Generator
import pytest
from playwright.sync_api import Browser, Page

from config.settings import settings


@pytest.fixture
def page(browser: Browser, request: pytest.FixtureRequest) -> Generator[Page, None, None]:
    context = browser.new_context(base_url=settings.base_url)
    context.set_default_timeout(settings.default_timeout_ms)
    page = context.new_page()

    yield page

    if request.node.rep_call.failed if hasattr(request.node, "rep_call") else False:
        page.screenshot(path=f"artifacts/{request.node.name}.png", full_page=True)

    context.close()
