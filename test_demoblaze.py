import json
import pytest
from playwright.sync_api import Playwright
from POM.demoblaze_loginpage import LoginPage
with open("data/user_credentials.json") as f:
    data = json.load(f)
    data_file = data["users"]

@pytest.fixture
def obj(page):
    return LoginPage(page)
@pytest.mark.login
def test_login_file(page,obj):
    obj.login_page(data_file["username"],data_file["password"])
    print("the URL is:",page.url)

def test_contact_page(page,obj):
    obj.contact_details(data_file["email"],data_file["password"],data_file["message"])

def test_about_us(page,obj):
    obj.about_us()

@pytest.mark.cart
def test_complete_cart_flow(page, obj):
    # Add Laptop
    obj.category_laptops()
    page.wait_for_timeout(2000)
    obj.clicking_on_laptops("MacBook air")

    obj.add_to_cart()

    # Add Monitor
    # page.click("text=Home")
    # obj.category_monitors()
    # page.wait_for_timeout(2000)
    # obj.clicking_on_monitors("Apple monitor 24")
    # obj.add_to_cart()
    # page.click("text=Home")


    # Add Phone
    # page.click("text=Home")
    # obj.category_phones()
    # page.wait_for_timeout(2000)
    # obj.clicking_on_phones(product_name="Iphone 6 32gb")
    # obj.add_to_cart()

    # Go to Cart
    obj.cart()

    # Verify Products

    page.wait_for_selector("text=MacBook air")
    # page.wait_for_selector("text=Apple monitor 24")
    # page.wait_for_selector("text=Iphone 6 32gb")

    assert page.locator("text=MacBook air").first.is_visible()
    # assert page.locator("text=Apple monitor 24").first.is_visible()
    # assert page.locator("text=Iphone 6 32gb").first.is_visible()


    #Delete

# def test_Delete_product1(page,obj):
#     initial_count = obj.get_cart_product_count()
#     print("initial count:",initial_count)
#     obj.delete_product()
#     after_delete_count = obj.get_cart_product_count()
#     print("after delete:",after_delete_count)
#     assert after_delete_count != initial_count
#     page.wait_for_timeout(2000)

def test_PlaceOrder_button(page,obj):
    obj.PlaceOrder_button()


def test_PlaceOrder_details(page,obj):
    obj.PlaceOrder_details(data_file["name1"],data_file["country"],data_file["city"],data_file["credit card"],data_file["month"],data_file["year"])
    page.wait_for_timeout(2000)


def test_purchase(page,obj):
    obj.purchase_order()
    page.wait_for_timeout(2000)

def test_ok_button(page,obj):
    obj.OK_button()
    page.wait_for_timeout(2000)

def test_again_phone(page, obj):
    # Add Laptop
    obj.category_laptops()
    obj.clicking_on_phones("Iphone 6 32gb")
    obj.add_to_cart()
    obj.cart()
    page.wait_for_timeout(1000)
    obj.delete_product()
    page.wait_for_timeout(1000)

def test_logout(page,obj):
    obj.log_out()
    print("log outed")
    page.wait_for_timeout(2000)







