from playwright.sync_api import sync_playwright
import json
import pytest
from pages.login_page import LoginPage

from pages import login_page

with open("data/user_credentials.json") as file:
    data = json.load(file)
    data_list= data["users"]
# @pytest.fixture
# def user_credentials():
#     return user_credentials()
@pytest.mark.parametrize("user_credentials",data_list)
def test_readfile(user_credentials):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        login_page= LoginPage(page)
        login_page.navigate()
        login_page.enter_name(user_credentials["user name"])
        page.wait_for_timeout(5000)
        login_page.enter_password(user_credentials["password"])
        page.wait_for_timeout(5000)
        browser.close()
