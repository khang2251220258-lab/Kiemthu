from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_add_single_product_to_cart(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    
    inventory.add_product_to_cart("Sauce Labs Backpack")
    assert inventory.get_cart_badge_number() == 1

def test_add_multiple_products(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    
    products = ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]
    for product in products:
        inventory.add_product_to_cart(product)
    
    assert inventory.get_cart_badge_number() == len(products)