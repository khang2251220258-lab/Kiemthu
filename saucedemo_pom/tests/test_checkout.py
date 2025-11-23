from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_checkout_success(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    InventoryPage(driver).add_product_to_cart("Sauce Labs Backpack")

    driver.get("https://www.saucedemo.com/cart.html")
    CartPage(driver).go_to_checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_info("Khang", "Nguyen", "700000")
    checkout.complete_checkout()

    assert checkout.get_success_message() == "Thank you for your order!"

def test_checkout_missing_info(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    InventoryPage(driver).add_product_to_cart("Sauce Labs Backpack")

    driver.get("https://www.saucedemo.com/cart.html")
    CartPage(driver).go_to_checkout()

    checkout = CheckoutPage(driver)
    checkout.click(CheckoutPage.CONTINUE_BTN)

    assert "Error" in checkout.get_error()
