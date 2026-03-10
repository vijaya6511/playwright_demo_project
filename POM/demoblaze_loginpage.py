class LoginPage:

    def __init__(self, page):
        self.page = page

        # Login locators
        self.login_link = page.locator("#login2")
        self.username_input = page.locator("#loginusername")
        self.password_input = page.locator("#loginpassword")
        self.login_button = page.locator("//button[text()='Log in']")

        # Contact locators
        self.contact_link = page.locator("a:has-text('contact')")
        self.recipient_email_input = page.locator("#recipient-email")
        self.recipient_name_input = page.locator("#recipient-name")
        self.message_textarea = page.locator("#message-text")
        self.contact_send_button = page.locator("//button[text()='Send message']")

        #About us
        self.about_us_link=page.locator("a:has-text('About us')")
        self.about_video=page.locator("//span[text()='Play Video']")
        self.aboutUs_close =page.locator("//div[@id='videoModal']//div[@class='modal-footer']//button[text()='Close']")

        #categories
        self.laptops= page.get_by_text("Laptops")
        self.monitors = page.get_by_text("Monitors")
        self.phones = page.get_by_text("Phones")

        #products adding to cart
        self.product_laptop = page.locator(".card-title")
        self.product_monitors = page.locator(".card-img-top img-fluid")
        self.product_phones = page.locator(".hrefc")

        #add to cart

        self.add_cart = page.get_by_text("Add to cart")

        #cart page
        self.cart_button =page.locator("#cartur")

        #product Delete

        self.delete = page.locator("//a[text()='Delete']")

        #place order

        self.PlaceOrder=page.locator("//button[text()='Place Order']")
        self.place_name=page.locator("#name")
        self.country=page.locator("#country")
        self.city=page.locator("#city")
        self.credit_card=page.locator("#card")
        self.month=page.locator("#month")
        self.year=page.locator("#year")

        #purchase button

        self.purchase = page.locator("//button[text()='Purchase']")

        #clicking on OK
        self.ok =page.locator("//button[text()='OK']")

        #close button
        #self.x = page.locator("//*[@id='orderModal']/div/div/div[1]/button")

        #logout
        self.logout_link = page.get_by_text("Log out")



    #login method

    def login_page(self,username,password):
        self.login_link.click()
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    # contact method

    def contact_details(self,email,name,message):
        self.contact_link.click()
        self.recipient_email_input.fill(email)
        self.recipient_name_input.fill(name)
        self.message_textarea.fill(message)
        self.contact_send_button.click()
    #About Us method

    def about_us(self):
        self.about_us_link.click()
        self.about_video.click()
        self.aboutUs_close.click()

    #category method
    def category_laptops(self):
        print("Clicking laptops")
        self.laptops.click()
        self.page.wait_for_selector(".card-title")
    def category_monitors(self):
        self.monitors.click()
        self.page.wait_for_selector(".card-title")

    def category_phones(self):
        self.phones.click()
        self.page.wait_for_selector(".card-title")

    #add products to cart
    def clicking_on_laptops(self,product_name):
        self.page.wait_for_selector(f"text={product_name}")
        self.page.get_by_text(product_name).click()
        self.page.wait_for_selector("text=Add to cart")

    def clicking_on_monitors(self,product_name):
        self.page.wait_for_selector(f"text={product_name}")
        self.page.get_by_text(product_name).click()
        self.page.wait_for_selector("text=Add to cart")

    def clicking_on_phones(self,product_name):
        self.page.wait_for_selector(f"text={product_name}")
        self.page.get_by_text(product_name).click()
        self.page.wait_for_selector("text=Add to cart")

    #products adding to the cart

    def add_to_cart(self):
        self.page.on("dialog", lambda dialog: dialog.accept())
        self.add_cart.click()

    #cart page

    def cart(self):
        self.cart_button.click()

    def delete_product(self):
        self.page.wait_for_selector("//a[text()='Delete']")
        self.delete.first.click()

    # def get_cart_product_count(self):
    #     return self.delete.count()

    #place order
    def PlaceOrder_button(self):
        self.PlaceOrder.click()
    #


    def PlaceOrder_details(self,name1,country,city,credit_card,month,year):
        self.place_name.fill(name1)
        self.country.fill(country)
        self.city.fill(city)
        self.credit_card.fill(credit_card)
        self.month.fill(month)
        self.year.fill(year)

    def purchase_order(self):
        self.purchase.click()

    def OK_button(self):
        self.ok.click()

    # def placeorder_cross(self):
    #      self.x.click()

    def log_out(self):
        self.logout_link.click()






