from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    """
    Page Object đại diện cho trang Giỏ hàng (Cart Page) của SauceDemo.
    """
    # Các bộ định vị (Locators) trên trang
    CART_ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    CART_ITEM_QTY = (By.CSS_SELECTOR, ".cart_quantity")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def get_first_item_name(self):
        """Lấy tên của sản phẩm đầu tiên xuất hiện trong giỏ hàng."""
        return self.get_text(self.CART_ITEM_NAME)

    def get_first_item_quantity(self):
        """Lấy số lượng của sản phẩm đầu tiên xuất hiện trong giỏ hàng."""
        return self.get_text(self.CART_ITEM_QTY)

    def click_checkout(self):
        """Nhấp nút Checkout."""
        self.click(self.CHECKOUT_BUTTON)

    def click_continue_shopping(self):
        """Nhấp nút Continue Shopping."""
        self.click(self.CONTINUE_SHOPPING_BUTTON)
