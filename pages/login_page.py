from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    """
    Page Object đại diện cho trang Đăng nhập (Login Page) của SauceDemo.
    """
    # Các bộ định vị (Locators) trên trang
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_CONTAINER = (By.CSS_SELECTOR, "h3[data-test='error']")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.saucedemo.com/"

    def open(self):
        """Mở trang đăng nhập."""
        self.driver.get(self.url)
        return self

    def enter_username(self, username):
        """Nhập tên tài khoản."""
        self.send_keys(self.USERNAME_INPUT, username)
        return self

    def enter_password(self, password):
        """Nhập mật khẩu."""
        self.send_keys(self.PASSWORD_INPUT, password)
        return self

    def click_login(self):
        """Nhấp nút Đăng nhập."""
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        """Thực hiện quy trình đăng nhập đầy đủ."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        """Lấy nội dung thông báo lỗi khi đăng nhập thất bại."""
        return self.get_text(self.ERROR_CONTAINER)

    def is_error_displayed(self):
        """Kiểm tra xem thông báo lỗi có hiển thị không."""
        return self.is_displayed(self.ERROR_CONTAINER, timeout=3)
