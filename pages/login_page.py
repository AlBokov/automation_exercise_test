from playwright.sync_api import Page

class LoginPage:

    def __init__(self, page):
        self.page = page
        # Локаторы для авторизации
        self.email_input = page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")

        # Локаторы для регистрации пользователя
        self.signup_name_input = page.get_by_role("textbox", name="Name")
        self.signup_email_input = page.locator("form").filter(has_text="Signup").get_by_placeholder("Email Address")
        self.sinup_button = page.get_by_role("button", name="Signup")

    # Методы для авторизации пользователя
    def enter_email_login(self, email: str):
        self.email_input.click()
        self.email_input.fill(email)

    def enter_password(self, password: str):
        self.password_input.click()
        self.password_input.fill(password)
        
    def click_login(self):
        self.login_button.click()

    def login(self, email: str, password: str):
        self.enter_email_login(email)
        self.enter_password(password)
        self.click_login()

    # Методы для перехода на страницу регистрации пользователя 
    def signup_name(self, username: str):
        self.signup_name_input.click()
        self.signup_name_input.fill(username)

    def signup_email(self, email: str):
        self.signup_email_input.click()
        self.signup_email_input.fill(email)

    def click_signup(self):
        self.sinup_button.click()

    def signup(self, username: str, email: str):
        self.signup_name(username)
        self.signup_email(email)
        self.click_signup()
        
