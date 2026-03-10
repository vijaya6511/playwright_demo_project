from playwright.sync_api import sync_playwright,expect
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://the-internet.herokuapp.com/javascript_alerts")
    page.wait_for_timeout(2000)
    def handling_alerts(dialog):
        if dialog.type=="alert":
            assert dialog.message == "I am a JS Alert"
            dialog.accept()
        elif dialog.type == "confirm":
            assert dialog.message == "I am a JS Confirm"
            dialog.accept()
        elif dialog.type == "prompt":
            assert dialog.message == "I am a JS prompt"
            dialog.accept("playwright")

    page.on("dialog",handling_alerts)

    page.get_by_text("Click for JS Alert").click()
    result1 = page.locator("#result")
    expect(result1).to_have_text("You successfully clicked an alert")
    print("result validated for alert:",result1.text_content())
    page.wait_for_timeout(2000)
    page.get_by_text("Click for JS Confirm").click()
    result2 =page.locator("#result")
    expect(result2).to_have_text("You clicked: Ok")
    print("result validated for confirm:",result2.text_content())
    page.wait_for_timeout(2000)
    page.get_by_text("Click for JS Prompt").click()
    result3 = page.locator("#result")
    expect(result3).to_have_text("You entered: playwright")
    print("result validated for prompt:",result3.text_content())
    page.wait_for_timeout(2000)




