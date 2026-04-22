import re
from playwright.sync_api import Playwright, sync_playwright, expect
from pages.login_page import LoginPage

email = "alexsmok4223@yandex.ru"
password = "1234567"

# Создание пользователя
def test_created_user(page) -> None:
    loginPage = LoginPage(page)

    page.goto("https://automationexercise.com/login")

    loginPage.signup("Alex", email)
    
    page.get_by_role("radio", name="Mr.").check()
    page.get_by_role("textbox", name="Password *").click()
    page.get_by_role("textbox", name="Password *").fill(password)
    page.locator("#days").select_option("23")
    page.locator("#months").select_option("5")
    page.locator("#years").select_option("1991")
    page.get_by_role("checkbox", name="Sign up for our newsletter!").check()
    page.get_by_role("checkbox", name="Receive special offers from").check()
    page.get_by_role("textbox", name="First name *").click()
    page.get_by_role("textbox", name="First name *").fill("ALex")
    page.get_by_role("textbox", name="Last name *").click()
    page.get_by_role("textbox", name="Last name *").fill("Test")
    page.get_by_role("textbox", name="Company", exact=True).click()
    page.get_by_role("textbox", name="Company", exact=True).fill("Test")
    page.get_by_role("textbox", name="Address * (Street address, P.").click()
    page.get_by_role("textbox", name="Address * (Street address, P.").fill("Test. Test 11")
    page.get_by_label("Country *").select_option("United States")
    page.get_by_role("button", name="Create Account").click()
    page.get_by_role("textbox", name="State *").click()
    page.get_by_role("textbox", name="State *").fill("USA")
    page.get_by_role("textbox", name="City * Zipcode *").click()
    page.get_by_role("textbox", name="City * Zipcode *").fill("Nebula1")
    page.locator("#zipcode").click()
    page.locator("#zipcode").fill("11")
    page.get_by_role("textbox", name="Mobile Number *").click()
    page.get_by_role("textbox", name="Mobile Number *").fill("12412421412")
    page.get_by_role("button", name="Create Account").click()
    expect(page.get_by_text("Account Created!")).to_be_visible()
    page.get_by_role("link", name="Continue").click()
    expect(page.locator("#header")).to_match_aria_snapshot("- link \" Logout\":\n  - /url: /logout")
    expect(page).to_have_url("https://automationexercise.com/")
    

# Удаление пользователя.
def test_delete_user(page):
    loginPage = LoginPage(page)
    page.goto("https://automationexercise.com/login")

    loginPage.login(email, password)

    page.get_by_role("link", name=" Delete Account").click(timeout=60000)

    expect(page.get_by_text("Account Deleted!")).to_be_visible()
    

