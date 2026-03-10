from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    #Hover

    # page.goto("https://the-internet.herokuapp.com/hovers")
    # page.hover("img[src = '/img/avatar-blank.jpg']")
    # page.wait_for_timeout(2000)

    #drag_and_drop

    # page.goto("https://the-internet.herokuapp.com/drag_and_drop")
    # page.drag_and_drop("#column-a","#column-b")
    # page.wait_for_timeout(2000)

    #double click

    page.goto("https://qa-practice.netlify.app/double-click")
    page.dblclick("#double-click-btn")
    page.wait_for_timeout(2000)



