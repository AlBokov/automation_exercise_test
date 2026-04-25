import re
from playwright.sync_api import Playwright, sync_playwright, expect
from pages.login_page import LoginPage
import time
from auxiliary_functions.auxiliary_functions import price_product

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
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

    if int(product_total_price_1) == (int(product_price_1) * int(product_count_1)):
        print(f'Сумма первого товара правильная')
    else:
        print(f'Сумма первого товара {product_total_price_1} НЕ правильная {(int(product_count_1) * int(product_count_1))}')
        
    
    if int(product_total_price_2) == (int(product_price_2) * int(product_count_2)):
        print(f'Сумма первого товара правильная')
    else:
        print(f'Сумма первого товара {product_total_price_2} НЕ правильная {(int(product_count_2) * int(product_count_2))}')
    

    browser.close()



