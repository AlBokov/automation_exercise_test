import re
from pages.home_page import HomePage
from playwright.sync_api import Playwright, expect, sync_playwright


def test_navigation_porduct_page(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigating_to_product()

    expect(page).to_have_url("https://automationexercise.com/products")
    expect(page).to_have_title("Automation Exercise - All Products")


def test_navigation_cart(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigating_to_card_product()

    expect(page).to_have_url("https://automationexercise.com/view_cart")
    expect(page).to_have_title("Automation Exercise - Checkout")

def test_navigation_signup_and_login(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigation_signup_login()

    expect(page).to_have_url("https://automationexercise.com/login")
    expect(page).to_have_title("Automation Exercise - Signup / Login")

def test_navigation_test_case(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigation_test_case_page()

    expect(page).to_have_url("https://automationexercise.com/test_cases")
    expect(page).to_have_title("Automation Practice Website for UI Testing - Test Cases")

def test_navigation_api_testin(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigation_api_testing()

    expect(page).to_have_url("https://automationexercise.com/api_list")
    expect(page).to_have_title("Automation Practice for API Testing")

def test_navigation_video_tutorials(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigation_video_tutorials()

    expect(page).to_have_url("https://www.youtube.com/c/AutomationExercise")
    expect(page).to_have_title("AutomationExercise - YouTube")

def test_navigation_contact(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigation_contact_us()

    expect(page).to_have_url("https://automationexercise.com/contact_us")
    expect(page).to_have_title("Automation Exercise - Contact Us")