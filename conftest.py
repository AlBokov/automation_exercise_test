import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    context = browser.new_context()
    # Таймаут ожидания увеличен
    context.set_default_timeout(30000)
    # Ручной запуск трассировки
    context.tracing.start(screenshots=True, snapshots=True, sources=True)
    page = browser.new_page()
    yield page
    page.close()

    # Остановка и сохранение трассировки
    context.tracing.stop(path="trace.zip")
    context.close()

    