import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_login_success(driver):
    """
    Kịch bản 1: Đăng nhập thành công với tài khoản hợp lệ.
    Xác minh: URL chuyển sang trang inventory và xuất hiện tiêu đề 'Products'.
    """
    login_page = LoginPage(driver)
    login_page.open()
    
    # Đăng nhập với tài khoản hợp lệ
    login_page.login("standard_user", "secret_sauce")
    
    # Chuyển tiếp sang trang danh sách sản phẩm
    inventory_page = InventoryPage(driver)
    
    # Assert kết quả
    assert "inventory.html" in inventory_page.get_current_url(), "Lỗi: Không chuyển hướng sang trang inventory.html"
    assert inventory_page.get_page_title() == "Products", "Lỗi: Tiêu đề trang sản phẩm không đúng"


def test_login_failure(driver):
    """
    Kịch bản 2: Đăng nhập thất bại với tài khoản/mật khẩu sai.
    Xác minh: Xuất hiện thông báo lỗi chính xác trên màn hình.
    """
    login_page = LoginPage(driver)
    login_page.open()
    
    # Đăng nhập với tài khoản sai mật khẩu
    login_page.login("standard_user", "wrong_password")
    
    # Assert kết quả báo lỗi
    assert login_page.is_error_displayed(), "Lỗi: Không hiển thị thông báo lỗi khi đăng nhập sai"
    error_msg = login_page.get_error_message()
    assert "Username and password do not match" in error_msg, f"Lỗi: Nội dung thông báo lỗi không đúng: '{error_msg}'"


def test_add_to_cart(driver):
    """
    Kịch bản 3: Thêm sản phẩm vào giỏ hàng và kiểm tra giỏ hàng.
    Xác minh: 
    1. Số lượng trên badge giỏ hàng tăng từ 0 lên 1.
    2. Chuyển vào giỏ hàng thấy đúng tên sản phẩm 'Sauce Labs Backpack' và số lượng là 1.
    """
    # Bước 1: Đăng nhập trước
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    
    inventory_page = InventoryPage(driver)
    
    # Bước 2: Kiểm tra số lượng ban đầu (phải bằng 0 hoặc không hiển thị badge)
    assert inventory_page.get_cart_badge_count() == "0", "Lỗi: Giỏ hàng không trống lúc đầu"
    
    # Bước 3: Thêm sản phẩm balo vào giỏ
    inventory_page.add_backpack_to_cart()
    
    # Bước 4: Kiểm tra badge giỏ hàng hiển thị số 1
    assert inventory_page.get_cart_badge_count() == "1", "Lỗi: Giỏ hàng không cập nhật số lượng lên 1"
    
    # Bước 5: Vào giỏ hàng kiểm tra thông tin
    inventory_page.go_to_cart()
    cart_page = CartPage(driver)
    
    assert cart_page.get_first_item_name() == "Sauce Labs Backpack", "Lỗi: Tên sản phẩm trong giỏ hàng không khớp"
    assert cart_page.get_first_item_quantity() == "1", "Lỗi: Số lượng sản phẩm trong giỏ hàng không khớp"


def test_logout(driver):
    """
    Kịch bản 4: Đăng xuất khỏi hệ thống.
    Xác minh: Quay trở lại trang đăng nhập (URL trang chủ) và hiển thị form đăng nhập.
    """
    # Bước 1: Đăng nhập
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    
    inventory_page = InventoryPage(driver)
    
    # Bước 2: Mở menu và nhấp Đăng xuất
    inventory_page.open_menu()
    inventory_page.click_logout()
    
    # Bước 3: Xác minh quay lại trang Login
    assert login_page.get_current_url() == "https://www.saucedemo.com/", "Lỗi: Không quay lại trang chủ đăng nhập"
    assert login_page.is_displayed(LoginPage.USERNAME_INPUT), "Lỗi: Form đăng nhập không hiển thị lại sau khi logout"
