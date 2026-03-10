from playwright.sync_api import sync_playwright
import pytest
import os
@pytest.fixture
def common_script(scope="function"):
    os.makedirs("failures",exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(record_video_dir="failures")
        page = context.new_page()
        page.goto("https://www.hackerrank.com/auth/login")
        yield page
def test_ss(common_script):
    page=common_script
    try:
        page.get_by_placeholder("Your username or email").click()
        page.get_by_placeholder("Your name").click()
    except:
        page.screenshot(path="failures/screenshot.png")
        print("took screenshot")
        raise
