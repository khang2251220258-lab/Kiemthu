from selenium.webdriver.common.by import By
from .base_page import BasePage

class InventoryPage(BasePage):
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    ADD_TO_CART_BTN = lambda self, product_name: (By.XPATH, f"//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//button")
    REMOVE_BTN = lambda self, product_name: (By.XPATH, f"//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//button[text()='Remove']")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES = (By.CLASS_NAME, "inventory_item_price")

    def add_product_to_cart(self, product_name):
        self.click(self.ADD_TO_CART_BTN(product_name))

    def get_cart_badge_number(self):
        if self.is_visible(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def sort_by(self, option_text):
        self.click(self.SORT_DROPDOWN)
        self.click((By.XPATH, f"//option[text()='{option_text}']"))

    def get_product_names(self):
        return [elem.text for elem in self.driver.find_elements(*self.PRODUCT_NAMES)]

    def get_product_prices(self):
        return [float(elem.text.replace("$", "")) for elem in self.driver.find_elements(*self.PRODUCT_PRICES)]