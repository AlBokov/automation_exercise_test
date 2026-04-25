from playwright.sync_api import Page

class HomePage:

    def __init__(self, page):
        self.product_page = page.get_by_role("link", name=" Products")
        self.cart_product = page.get_by_role("link", name=" Cart")
        self.signup_login_page = page.get_by_role("link", name=" Signup / Login")
        self.test_case = page.get_by_role("link", name=" Test Cases")
        self.api_testing = page.get_by_role("link", name=" API Testing")
        self.video_tutorials = page.get_by_role("link", name=" Video Tutorials")
        self.contact_us = page.get_by_role("link", name=" Contact us")
        self.subscription_form_input = page.get_by_role("textbox", name="Your email address")
        self.subscription_button = page.locator("#subscribe")

    def navigating_to_product(self): 
        self.product_page.click()

    def navigating_to_card_product(self):
        self.cart_product.click()

    def navigation_signup_login(self):
        self.signup_login_page.click()

    def navigation_test_case_page(self):
        self.test_case.click()

    def navigation_api_testing(self):
        self.api_testing.click()

    def navigation_video_tutorials(self):
        self.video_tutorials.click()

    def navigation_contact_us(self):
        self.contact_us.click()

    def subscription_form(self, email: str):
        self.subscription_form_input.click()
        self.subscription_form_input.fill(email)
        self.subscription_button("#subscribe").click()
        