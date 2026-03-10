#
import pytest
from playwright.sync_api import Playwright, sync_playwright

@pytest.fixture(scope="module")
def page(request):
    browser_name = request.config.getoption("--browser")[0]
    with sync_playwright() as p:
        #browser = p.firefox.launch(headless=False)
        browser = getattr(p, browser_name).launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.demoblaze.com")
        yield page
        browser.close()
#
#
#
import pytest
# from playwright.sync_api import sync_playwright

# def pytest_addoption(parser):
#     parser.addoption("--browser", action="store", default="chromium")

# @pytest.fixture(scope="function")
# def page(request):
#     browser_name = request.config.getoption("--browser")
#
#     with sync_playwright() as p:
#         if browser_name == "chromium":
#             browser = p.chromium.launch(headless=False)
#
#         elif browser_name == "firefox":
#             browser = p.firefox.launch(headless=False)
#
#         elif browser_name == "webkit":
#             browser = p.webkit.launch(headless=False)
#
#         elif browser_name == "edge":
#             browser = p.chromium.launch(channel="msedge", headless=False)
#
#         yield page
#         browser.close()

