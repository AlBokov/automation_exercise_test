import re
import pytest
from playwright.sync_api import Playwright, sync_playwright, expect

@pytest.mark.parametrize(
    "username, password, expected_result",
    [
        ("Alexsmok42@yandex.ru", "123456", "Logged in as Alex"),
        ("Alexsmok@yandex.ru", "123456", "Your email or password is"),
        ("Alexsmok42@yandex.ru", "12223456", "Your email or password is")
    ]
)
# Успешная авторизация. 
def test_authorization_successful(page, username, password, expected_result):
    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name=" Signup / Login").click()
    page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").click()
    page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").fill(username)
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text(expected_result)).to_be_visible()

"""
# Используется не верная почта
def test_authorization_with_an_incorrect_email(page):
    page.goto("https://automationexercise.com/login")
    page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").click()
    page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").fill("Alexsmok@yandex.ru")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("123456")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Your email or password is")).to_be_visible()

# Не верный пароль
def test_authorization_with_an_incorrect_password(page):
    page.goto("https://automationexercise.com/login")
    page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").click()
    page.locator("form").filter(has_text="Login").get_by_placeholder("Email Address").fill("Alexsmok42@yandex.ru")
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill("12223456")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Your email or password is")).to_be_visible()


"""

# Проверка формы обратной связи
def feedback_form(page):
    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name=" Contact us").click()
    expect(page.get_by_role("heading", name="Contact Us")).to_be_visible()
    page.get_by_role("textbox", name="Name").click()
    page.get_by_role("textbox", name="Name").fill("Alex")
    page.get_by_role("textbox", name="Email", exact=True).click()
    page.get_by_role("textbox", name="Email", exact=True).fill("alex42@test.ru")
    page.get_by_role("textbox", name="Subject").click()
    page.get_by_role("textbox", name="Subject").fill("None")
    page.get_by_role("textbox", name="Your Message Here").click()
    page.get_by_role("textbox", name="Your Message Here").fill("Hello, Kitte!")
    page.get_by_role("button", name="Choose File").click()
    page.get_by_role("button", name="Choose File").set_input_files("banner (1).png")
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.get_by_role("button", name="Submit").click()
    expect(page.get_by_role("heading", name="Get In Touch")).to_be_visible()
    page.get_by_role("link", name=" Home").click()
    expect(page).to_have_url("https://automationexercise.com/")