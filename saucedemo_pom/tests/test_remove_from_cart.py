from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_remove_from_cart_page(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")

    inv = InventoryPage(driver)
    inv.add_product_to_cart("Sauce Labs Backpack")

    driver.get("https://www.saucedemo.com/cart.html")

    # FIX: thiếu import By
    driver.find_element(By.XPATH, '//button[contains(text(), "Remove")]').click()

    assert "Remove" not in driver.page_source
