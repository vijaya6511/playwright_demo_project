from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.flipkart.com/")
    #page.locator("input[name='q']").focus()
    page.get_by_role("textbox", name="Search for Products, Brands").focus()
    page.keyboard.type("mobile")
    page.wait_for_timeout(5000)
    page.keyboard.press("Control+A")
    page.wait_for_timeout(5000)
    page.keyboard.press("Backspace")
    page.wait_for_timeout(5000)
    page.keyboard.press("Enter")
    page.wait_for_timeout(5000)

