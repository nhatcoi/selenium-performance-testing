from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

class BasePage:
    """
    Lớp cơ sở đại diện cho một trang Web. Tất cả các Page Object khác sẽ thừa kế từ lớp này.
    Chứa các phương thức tiện ích để thao tác với phần tử giao diện một cách an toàn và tin cậy.
    """
    def __init__(self, driver):
        self.driver = driver
        self.wait_time = 10

    def find_element(self, locator, timeout=None):
        """Tìm một phần tử trên trang sau khi nó hiển thị."""
        timeout = timeout or self.wait_time
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def find_elements(self, locator, timeout=None):
        """Tìm danh sách các phần tử trên trang sau khi chúng hiển thị."""
        timeout = timeout or self.wait_time
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_all_elements_located(locator)
        )

    def click(self, locator, timeout=None, force_js=False):
        """Đợi một phần tử có thể click được và nhấp chuột vào nó."""
        timeout = timeout or self.wait_time
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        if force_js:
            self.driver.execute_script("arguments[0].click();", element)
        else:
            try:
                element.click()
            except Exception:
                # Graceful fallback sang JS click
                self.driver.execute_script("arguments[0].click();", element)

    def send_keys(self, locator, text, clear_first=True, timeout=None):
        """Đợi phần tử hiển thị, xóa nội dung cũ (nếu có) và nhập chuỗi ký tự."""
        timeout = timeout or self.wait_time
        element = self.find_element(locator, timeout)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def get_text(self, locator, timeout=None):
        """Lấy nội dung văn bản của một phần tử."""
        timeout = timeout or self.wait_time
        element = self.find_element(locator, timeout)
        return element.text

    def is_displayed(self, locator, timeout=None):
        """Kiểm tra xem phần tử có hiển thị trên trang hay không."""
        timeout = timeout or self.wait_time
        try:
            self.find_element(locator, timeout)
            return True
        except:
            return False

    def get_current_url(self):
        """Lấy URL hiện tại của trình duyệt."""
        return self.driver.current_url

    def get_title(self):
        """Lấy tiêu đề trang hiện tại."""
        return self.driver.title
