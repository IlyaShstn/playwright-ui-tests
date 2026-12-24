from playwright.sync_api import sync_playwright

from config.settings import settings


def test_alicante_page_opens() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=settings.headless)
        context = browser.new_context(base_url=settings.base_url)
        page = context.new_page()
        page.set_default_timeout(settings.default_timeout_ms)

        response = page.goto(settings.airport_path, wait_until="domcontentloaded")
        assert response is not None
        assert response.status < 400, f"Unexpected status: {response.status}"

        page.screenshot(path="artifacts/step2_check.png", full_page=False)
        browser.close()
