# BÁO CÁO BÀI TẬP THỰC HÀNH: KIỂM THỬ TỰ ĐỘNG VỚI SELENIUM

## THÔNG TIN SINH VIÊN
- **Họ và tên**: [Họ và tên của bạn]
- **Mã số sinh viên**: [Mã số sinh viên của bạn]
- **Lớp / Khóa học**: [Lớp của bạn]
- **Môn học**: Đảm bảo chất lượng và Kiểm thử phần mềm / Kiểm thử phần mềm tự động

---

## 1. Giới thiệu dự án
Dự án này thực hiện xây dựng bộ kịch bản kiểm thử tự động (Automation Testing) cho website thương mại điện tử giả lập [SauceDemo](https://www.saucedemo.com/) sử dụng công cụ **Selenium WebDriver** kết hợp với framework **pytest** trong ngôn ngữ lập trình **Python**.

Dự án áp dụng mô hình thiết kế **Page Object Model (POM)** để phân tách rõ ràng giữa cấu trúc giao diện trang web (Locators & Actions) và kịch bản kiểm thử (Test Cases), giúp mã nguồn dễ bảo trì, dễ mở rộng và giảm trùng lặp mã.

---

## 2. Danh sách các Kịch bản kiểm thử (Test Cases)
Dự án xây dựng tổng cộng **04 test cases** (vượt yêu cầu tối thiểu là 3 kịch bản):

| STT | Tên Test Case | Mô tả kịch bản | Kết quả mong đợi |
|:---:|:---|:---|:---|
| **1** | `test_login_success` | Đăng nhập với tài khoản hợp lệ (`standard_user` / `secret_sauce`) | Đăng nhập thành công, chuyển hướng đến trang danh mục sản phẩm (`/inventory.html`) có tiêu đề "Products". |
| **2** | `test_login_failure` | Đăng nhập với mật khẩu sai (`standard_user` / `wrong_password`) | Đăng nhập thất bại, hiển thị thông báo lỗi: *"Epic sadface: Username and password do not match any user in this service"*. |
| **3** | `test_add_to_cart` | Thêm sản phẩm "Sauce Labs Backpack" vào giỏ hàng | Số lượng sản phẩm trên giỏ hàng cập nhật từ `0` thành `1`. Khi vào trang giỏ hàng (`/cart.html`), tên sản phẩm đúng là "Sauce Labs Backpack" và số lượng là `1`. |
| **4** | `test_logout` | Thực hiện đăng xuất khỏi hệ thống | Đăng xuất thành công, người dùng được đưa trở lại trang đăng nhập gốc (`/`), form nhập tài khoản hiển thị đầy đủ. |

---

## 3. Cấu trúc thư mục dự án (Mô hình POM)
```text
.
├── .gitignore               # Cấu hình bỏ qua các thư mục tạm/venv khi commit Git
├── requirements.txt         # Khai báo các thư viện phụ thuộc (Selenium, pytest)
├── README.md                # Tài liệu hướng dẫn & Báo cáo kết quả kiểm thử
├── pages/                   # Thư mục chứa các Page Objects đại diện cho giao diện trang
│   ├── __init__.py
│   ├── base_page.py         # Lớp cơ sở (BasePage) định nghĩa các thao tác Selenium cơ bản
│   ├── login_page.py        # Trang Đăng nhập (LoginPage)
│   ├── inventory_page.py    # Trang danh mục sản phẩm & menu điều hướng (InventoryPage)
│   └── cart_page.py         # Trang chi tiết giỏ hàng (CartPage)
└── tests/                   # Thư mục chứa kịch bản kiểm thử và cấu hình chạy test
    ├── __init__.py
    ├── conftest.py          # Fixture khởi tạo & giải phóng WebDriver tự động
    └── test_saucedemo.py    # File chứa các hàm test pytest thực hiện kiểm thử tự động
```

---

## 4. Hướng dẫn cài đặt và chạy thử nghiệm

### Yêu cầu hệ thống
- Đã cài đặt **Python 3.10 trở lên**
- Đã cài đặt một trong các trình duyệt: **Google Chrome / Google Chrome Dev** hoặc **Microsoft Edge**.

### Các bước cài đặt

**Bước 1: Clone hoặc tải mã nguồn dự án về máy**
```bash
git clone <link-github-repo-cua-ban>
cd codebase-mcp
```

**Bước 2: Khởi tạo môi trường ảo Python (Virtual Environment)**
```bash
python3 -m venv .venv
```

**Bước 3: Kích hoạt môi trường ảo**
- Trên macOS/Linux:
  ```bash
  source .venv/bin/activate
  ```
- Trên Windows:
  ```cmd
  .venv\Scripts\activate
  ```

**Bước 4: Cài đặt các thư viện cần thiết**
```bash
pip install -r requirements.txt
```

---

## 5. Thực thi các ca kiểm thử và xem Báo cáo kết quả

Chạy lệnh dưới đây để bắt đầu chạy kiểm thử tự động và xuất báo cáo kết quả ra tệp HTML:
```bash
pytest -v --html=report.html --self-contained-html
```

### Kết quả mong đợi sau khi chạy:
- Tất cả **4 kịch bản kiểm thử** đều phải báo trạng thái **PASSED**.
- Một tệp báo cáo giao diện trực quan mang tên `report.html` sẽ được tạo ra tại thư mục gốc. Bạn có thể nhấp đúp vào tệp này để mở bằng trình duyệt Web (Chrome/Edge/Safari) và xem thống kê kết quả.
