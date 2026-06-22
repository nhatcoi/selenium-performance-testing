from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    """
    Page Object đại diện cho trang Danh sách sản phẩm (Inventory Page) của SauceDemo.
    """
    # Các bộ định vị (Locators) trên trang
    PAGE_TITLE = (By.CSS_SELECTOR, "span.title")
    ADD_BACKPACK_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CSS_SELECTOR, "span.shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, "a.shopping_cart_link")
    
    # Menu bên trái (Burger Menu) và Đăng xuất
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def get_page_title(self):
        """Lấy tiêu đề của trang hiện tại (ví dụ: 'Products')."""
        return self.get_text(self.PAGE_TITLE)

    def add_backpack_to_cart(self):
        """Thêm sản phẩm Sauce Labs Backpack vào giỏ hàng."""
        self.click(self.ADD_BACKPACK_BUTTON, force_js=True)
        return self

    def get_cart_badge_count(self):
        """Lấy số lượng sản phẩm đang hiển thị trên biểu tượng giỏ hàng."""
        if self.is_displayed(self.CART_BADGE, timeout=3):
            return self.get_text(self.CART_BADGE)
        return "0"

    def go_to_cart(self):
        """Chuyển hướng đến trang Giỏ hàng."""
        self.click(self.CART_LINK, force_js=True)

    def open_menu(self):
        """Mở menu bên trái."""
        self.click(self.MENU_BUTTON, force_js=True)
        return self

    def click_logout(self):
        """Đợi menu mở và nhấp vào nút Đăng xuất."""
        self.click(self.LOGOUT_LINK, force_js=True)
