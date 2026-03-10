
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False,slow_mo=10)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.demoblaze.com/")
   # page.locator(".modal-footer button.btn.btn-primary", has_text="Sign up").click()
    #page.locator("//div[@id='signInModal']//div[@class='modal-footer']//button[text()='Sign up']").click()
    page.click("#login2")
    page.fill("#loginusername","praval")
    page.fill("#loginpassword","praval")
    page.locator("//button[text()='Log in']").click()
    #page.get_by_role("link",name="contact").click()
    page.click("a:has-text('contact')")
    page.fill("#recipient-email","test@123")
    page.fill("#recipient-name", "test")
    page.fill("#message-text", "need help")
    #page.click("button:has-text('Close')")
    page.click("button:has-text('Send message')")
    page.wait_for_timeout(1000)
    page.click("a:has-text('About us')")
    # page.click("span:has-text('play video')")
    # page.click("//button[@class ='btn btn-secondary']")
    # page.click("button.btn.btn-secondary")
    page.locator("//span[text()='Play Video']").click()
    page.wait_for_timeout(5000)
    page.locator("//div[@id='videoModal']//div[@class='modal-footer']//button[text()='Close']").click()
    #page.locator("#videoModal button.btn.btn-secondary").click()

    #page.click("//button[@data-dismiss='modal']")
    #page.get_by_role("button", name="Close").click()
    #page.locator(".modal.show .modal-footer button.btn-secondary").click()
    page.get_by_text("Laptops").click()
    page.wait_for_timeout(2000)

    browser.close()




# @pytest.mark.cart
# def test_complete_cart_flow(page, obj):
#     obj.login_page(data_file["username"], data_file["password"])
#     page.wait_for_timeout(2000)
#     # Add products
#     obj.category_laptops()
#     obj.clicking_on_laptops("Sony vaio i5")
#     obj.add_to_cart()
#     page.click("text=Home")
#
#     obj.category_monitors()
#     obj.clicking_on_monitors("Apple monitor 24")
#     obj.add_to_cart()
#     page.click("text=Home")
#
#     obj.category_phones()
#     obj.clicking_on_phones("Iphone 6 32gb")
#     obj.add_to_cart()
#
#     # Go to cart
#     obj.cart()

    # Delete one product
    # initial = obj.get_cart_product_count()
    # obj.delete_product()
    # page.wait_for_timeout(1000)
    # assert obj.get_cart_product_count() == initial
    #
    # # Place Order
    # obj.PlaceOrder_button()
    #
    # # Wait for modal to appear
    # page.wait_for_selector("#orderModal", state="visible")
    #
    # # Fill details
    # obj.place_name.fill(data_file["name1"])
    # obj.country.fill(data_file["country"])
    # obj.city.fill(data_file["city"])
    # obj.credit_card.fill(data_file["credit card"])
    # obj.month.fill(data_file["month"])
    # obj.year.fill(data_file["year"])
    #
    # # Purchase
    # obj.purchase_order()
    #
    # # Click OK
    # obj.OK_button()
