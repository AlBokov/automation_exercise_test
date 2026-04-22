import re
from playwright.sync_api import Playwright, sync_playwright, expect
from pages.login_page import LoginPage
import time


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://automationexercise.com/login")

    LoginPage = LoginPage(page)

    LoginPage.login("alex244", "11111")

    time.sleep(10)

    browser.close()


