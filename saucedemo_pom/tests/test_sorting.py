from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_sort_name_a_to_z(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.sort_by("Name (A to Z)")
    names = inv.get_product_names()
    assert names == sorted(names)

def test_sort_name_z_to_a(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.sort_by("Name (Z to A)")
    names = inv.get_product_names()
    assert names == sorted(names, reverse=True)

def test_sort_price_low_to_high(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.sort_by("Price (low to high)")
    prices = inv.get_product_prices()
    assert prices == sorted(prices)

def test_sort_price_high_to_low(driver):
    LoginPage(driver).login("standard_user", "secret_sauce")
    inv = InventoryPage(driver)
    inv.sort_by("Price (high to low)")
    prices = inv.get_product_prices()
    assert prices == sorted(prices, reverse=True)