class LoginPage:
    def __init__(self,page):
        self.page = page
        self.username_input=page.get_by_placeholder("Your username or email")
        self.password_input=page.get_by_placeholder("Your password")
    def navigate(self):
        self.page.goto("https://www.hackerrank.com/auth/login")
    def enter_name(self, username):
        self.username_input.fill(username)

    def enter_password(self, password):
        self.password_input.fill(password)

