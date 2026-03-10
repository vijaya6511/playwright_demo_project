from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo = 1000)
    context = browser.new_context()
    page = browser.new_page()
    page.goto("https://www.google.com/")
    #page.wait_for_timeout(2000)
    browser.close()


