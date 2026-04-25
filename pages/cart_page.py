from playwright.sync_api import Page

class CartPage:
    def __init__(self, page):
        self.subscription_form_input = page.get_by_role("textbox", name="Your email address")
        self.subscription_button = page.locator("#subscribe")


    def subscription_form(self, email: str):
        self.subscription_form_input.click()
        self.subscription_form_input.fill(email)
        self.subscription_button.click()