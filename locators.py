from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo = 1000)
    #context = browser.new_context()
    page = browser.new_page()
    page.goto("https://www.instagram.com/accounts/login/?hl=en")
    #page.get_by_role("link", name="Sign up").wait_for(state="visible", timeout=5000)
    # page.get_by_role( "button",name="Sign up").click()
    page.locator("text = Sign up").click()
    page.locator("input[name= 'emailOrPhone']").wait_for(state = "visible",timeout= 5000)
    page.locator("input[name='emailOrPhone']").fill("dummy user")
    page.locator("input[name='username']").fill("dummy user")
    page.locator("input[name='Password']").fill("123456")

    #page.get_by_placeholder("Phone number, username, or email").fill("dummy user")
    #page.locator("input[name='username']").fill("dummy user")
    #page.locator("input[name = 'Password']").fill("123456")
    page.wait_for_timeout(2000)
    browser.close()
