from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://demo.automationtesting.in/Frames.html")
    page.frame_locator("#singleframe").locator("input[type='text']").nth(0).fill("first textbox")
    page.wait_for_timeout(2000)
    page.get_by_text("Iframe with in an Iframe").click()
    outer_frame = page.frame_locator("iframe[src='MultipleFrames.html']")
    inner_frame = outer_frame.frame_locator("iframe[src='SingleFrame.html']")
    inner_frame.locator("input[type='text']").fill("helloo")
    page.wait_for_timeout(2000)

    browser.close()





