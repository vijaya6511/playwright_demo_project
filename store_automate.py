from asyncio import wait_for

from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=10)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.demoblaze.com/")
    page.wait_for_timeout(500)
    #page.click("a.has_text(Sign up)")
    page.fill("#sign-username","hlooo")
    page.fill("#sign-password","hlooo")
    page.locator(".modal-footer button.btn.btn-primary", has_text="Sign up").click()
    page.wait_for_timeout(1000)

    # page.locator("#signInModal").wait_for(state="hidden")
    # page.wait_for_timeout(1000)
    # page.click("#login2")
    # page.get_by_role("link",name="contact").click()
    # page.click("a:has-text('contact')")
    # page.fill("#recipient-email","test@123")
    # page.fill("#recipient-name", "test")
    # page.fill("#message-text", "need help")
    #
    # #page.get_by_role("link",name="Send message").click()
    # #page.click("button:has-text('Close')")
    # page.click("button:has-text('Send message')")
    # page.click("a:has-text('About us')")
    # page.click("span:has-text('play video')")
    # #page.click("//button[@class ='btn btn-secondary']")
    # #page.click("button.btn.btn-secondary")
    # page.locator("#videoModal button.btn.btn-secondary").click()
    #
    # page.wait_for_timeout(5000)
    # #page.click("//button[@data-dismiss='modal']")
    # #page.click("//button[@class='close']")

    browser.close()
