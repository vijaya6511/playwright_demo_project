from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless= False,slow_mo = 1000)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.instagram.com/accounts/login/?hl=en")
    #@page.locator("//input[@name='username']").wait_for(state = "visible",timeout =5000 )
    #@page.locator("//input[@name='username']").fill("dummy@gmail.com")
    page.locator("//input[@aria-label='Phone number, username, or email']").fill("dummy@gmail.com")
    page.locator("//input[@type ='password']").fill("Testttt@6578")
    page.get_by_role("button",name='Log in').click()
    page.wait_for_timeout(5000)
    browser.close()


