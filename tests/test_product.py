
import re
from playwright.sync_api import Playwright, sync_playwright, expect
from pages.home_page import HomePage
from auxiliary_functions.auxiliary_functions import price_product


def test_all_product_page(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigating_to_product()

    expect(page).to_have_title("Automation Exercise - All Products")
    expect(page).to_have_url("https://automationexercise.com/products")
    expect(page.get_by_text("All Products  Added! Your")).to_be_visible()


def test_description_product(page):
    page.goto("https://automationexercise.com/products")

    page.get_by_role("link", name=" View Product").first.click()

    expect(page).to_have_url("https://automationexercise.com/product_details/1")
    expect(page.get_by_role("heading", name="Blue Top")).to_be_visible()
    expect(page.get_by_text("Category: Women > Tops")).to_be_visible()
    expect(page.get_by_text("Rs.")).to_be_visible()
    expect(page.get_by_text("Brand: Polo")).to_be_visible()
    expect(page.get_by_text("Condition: New")).to_be_visible()
    expect(page.get_by_text("Availability: In Stock")).to_be_visible()
    expect(page.get_by_text("Quantity:")).to_be_visible()

def search_product(page):
    home_page = HomePage(page)

    page.goto("https://automationexercise.com")

    home_page.navigating_to_product()

    page.get_by_role("textbox", name="Search Product").click()
    page.get_by_role("textbox", name="Saerch Product").fill("Winter Top")
    page.locator("#submit_search").click()
    page.to_vave_url("https://automationexercise.com/products?search=Winter%20Top")
    expect(page.get_by_role("heading", name="Searched Products")).to_be_visible()
    expect(page.locator("div").filter(has_text="Rs. 600 Winter Top Add to").nth(4)).to_be_visible()


def add_product_in_cart(page):
    home_page = HomePage(page)
    
    page.goto("https://automationexercise.com")

    home_page.navigating_to_product()

    page.goto("https://automationexercise.com/products")

    
    element = page.get_by_text("Add to cart").nth(3)
    box = element.bounding_box()
    # Эмулируем движение мыши с остановкой на элементе
    page.mouse.move(box["x"] + box["width"]/2, box["y"] + box["height"]/2)
    page.wait_for_timeout(500)  # Даём время на срабатывание динамики
    element.click()
    page.get_by_role("button", name="Continue Shopping").click()
    element = page.get_by_text("Add to cart").nth(1)
    box = element.bounding_box()
    # Эмулируем движение мыши с остановкой на элементе
    page.mouse.move(box["x"] + box["width"]/2, box["y"] + box["height"]/2)
    page.wait_for_timeout(500)  # Даём время на срабатывание динамики
    element.click()
    page.get_by_role("button", name="Continue Shopping").click()
    page.get_by_role("link", name=" Cart").click()
    page.locator("#product-2").get_by_role("cell", name="1").click()
    page.get_by_role("cell", name="Rs.").nth(1).click()
    page.get_by_role("cell", name="Rs.").nth(2).click()
    page.locator("#product-1").get_by_role("cell", name="1").click()
    page.get_by_role("cell", name="Rs.").nth(3).click()

    product_price_1 = price_product(page.locator("#product-2 .cart_price p").text_content())
    product_price_2 = price_product(page.locator("#product-1 .cart_price p").text_content())

    product_count_1 = price_product(page.locator("#product-2 .cart_quantity").text_content())
    product_count_2 = price_product(page.locator("#product-1 .cart_quantity").text_content())

    product_total_price_1 = price_product(page.locator("#product-2 .cart_total_price").text_content())
    product_total_price_2 = price_product(page.locator("#product-1 .cart_total_price").text_content())

    expected_1 = (int(product_price_1) * int(product_count_1))
    expected_2 = (int(product_price_2) * int(product_count_2))

    assert int(product_total_price_1) == expected_1
    assert int(product_total_price_2) == expected_2