import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

@pytest.fixture(scope="function")
def driver():
    """
    Fixture khởi tạo WebDriver trước mỗi kịch bản test và giải phóng nó sau khi test xong.
    Hỗ trợ tự động tìm Chrome Dev, Chrome chuẩn, hoặc fallback về Edge trên hệ điều hành macOS.
    Chạy ở chế độ không giao diện (headless) để tránh bung cửa sổ gây gián đoạn.
    """
    driver_instance = None
    
    # Định nghĩa các đường dẫn nhị phân có thể có trên macOS
    chrome_dev_path = "/Applications/Google Chrome Dev.app/Contents/MacOS/Google Chrome Dev"
    chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    edge_path = "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"
    
    # 1. Thử nghiệm khởi tạo Chrome/Chrome Dev
    try:
        options = ChromeOptions()
        options.add_argument("--headless=new")  # Chạy không giao diện (headless) mới
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        
        # Chỉ định đường dẫn nhị phân nếu tồn tại Chrome Dev hoặc Chrome chuẩn
        if os.path.exists(chrome_dev_path):
            options.binary_location = chrome_dev_path
            print("Đang khởi chạy Chrome Dev...")
        elif os.path.exists(chrome_path):
            options.binary_location = chrome_path
            print("Đang khởi chạy Google Chrome...")
            
        driver_instance = webdriver.Chrome(options=options)
    except Exception as e_chrome:
        print(f"Không khởi chạy được Chrome ({e_chrome}). Đang chuyển hướng sang Edge...")
        
        # 2. Thử nghiệm khởi tạo Microsoft Edge làm phương án dự phòng
        try:
            options = EdgeOptions()
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--disable-gpu")
            options.add_argument("--window-size=1920,1080")
            
            if os.path.exists(edge_path):
                options.binary_location = edge_path
                
            driver_instance = webdriver.Edge(options=options)
            print("Đang khởi chạy Microsoft Edge...")
        except Exception as e_edge:
            raise RuntimeError(
                f"LỖI: Không thể khởi chạy cả trình duyệt Chrome và Edge. "
                f"Chi tiết lỗi Chrome: {e_chrome} | Chi tiết lỗi Edge: {e_edge}"
            )

    driver_instance.maximize_window()
    driver_instance.implicitly_wait(5)
    
    yield driver_instance
    
    # Đóng trình duyệt sau khi kiểm thử hoàn tất
    driver_instance.quit()
