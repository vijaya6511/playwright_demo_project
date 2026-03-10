from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/windows")
    print("pages before click:",len(context.pages))
    with context.expect_page() as new_page:
        page.click( "text=Click Here")
    p = new_page.value
    p.wait_for_load_state()
    print("after click:",len(context.pages))
    print(p.url)
