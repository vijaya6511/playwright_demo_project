from playwright.sync_api import sync_playwright
import pytest
import pandas as pd
df = pd.read_excel("data/sheet1.xlsx")
print(df.head())
@pytest.mark.parametrize("username,password",df.values.tolist())
def test_readfile(username,password):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        page.goto("https://www.hackerrank.com/auth/login")
        page.get_by_placeholder("Your username or email").fill(username)
        #page.wait_for_timeout(5000)
        page.get_by_placeholder("Your password").fill(password)
        #page.wait_for_timeout(5000)


