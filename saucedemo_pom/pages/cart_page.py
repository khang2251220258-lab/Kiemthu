from selenium.webdriver.common.by import By
from .base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from .checkout_page import CheckoutPage

class CartPage(BasePage):
    CHECKOUT_BTN = (By.ID, "checkout")
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    
    REMOVE_BTN_BY_NAME = lambda self, name: (
        By.XPATH, f"//div[@class='cart_item_label']//div[text()='{name}']/following-sibling::div//button[text()='Remove']"
    )

    def go_to_checkout(self):
        self.click(self.CHECKOUT_BTN)

        # Chuyển sang trang checkout -> cần chờ input xuất hiện
        self.wait.until(EC.visibility_of_element_located(CheckoutPage.FIRST_NAME))

    def remove_product(self, product_name):
        self.click(self.REMOVE_BTN_BY_NAME(product_name))
