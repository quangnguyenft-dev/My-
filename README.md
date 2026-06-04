# My- Test Automation Tool Demo

Công cụ tự động hóa kiểm thử website với hỗ trợ ADB/Scrcpy, Selenium, và Computer Vision.

## 🎯 Tính năng

- ✅ Tự động tìm kiếm ngẫu nhiên từ từ khóa Excel
- ✅ Delay ngẫu nhiên (2-5 phút) giữa các hành động
- ✅ Di chuột tự nhiên, click giống người dùng thực
- ✅ Cuộn trang ngẫu nhiên
- ✅ Xem chi tiết bài viết 2-10 phút
- ✅ Hỗ trợ Selenium (Chrome)
- ✅ Hỗ trợ ADB/Scrcpy cho Android
- ✅ Log chi tiết tất cả hoạt động

## 📋 Yêu cầu

### Hệ thống
- Python 3.8+
- Chrome/Chromium
- (Tùy chọn) ADB cho Android automation

### Cài đặt Python

```bash
# Clone repo
git clone https://github.com/quangnguyenft-dev/My-.git
cd My-

# Cài dependencies
pip install -r requirements.txt

# Tạo file keywords
python setup_keywords.py
```

### Cài đặt ADB (Tùy chọn)

**Windows:**
```bash
choco install adb
# hoặc tải từ https://developer.android.com/tools/adb
```

**macOS:**
```bash
brew install android-platform-tools
```

**Linux:**
```bash
sudo apt-get install android-tools-adb
```

## 🚀 Sử dụng

### 1. Kiểm thử Website (Selenium)

```bash
# Cập nhật URL website trong automation_tool.py
# CONFIG['website_url'] = 'http://localhost:8000'

python automation_tool.py
```

### 2. Kiểm thử Android (ADB/Scrcpy)

```python
# Trong automation_tool.py, thay đổi config:
CONFIG['use_adb'] = True
CONFIG['website_url'] = 'http://192.168.x.x:8000'  # IP của PC

# Chạy Scrcpy trước
scrcpy

# Rồi chạy tool
python automation_tool.py
```

### 3. Tùy chỉnh Keywords

Chỉnh sửa file `keywords.xlsx` với các từ khóa của bạn.

## ⚙️ Cấu hình

Chỉnh sửa `CONFIG` trong `automation_tool.py`:

```python
CONFIG = {
    'website_url': 'http://localhost:8000',     # URL website
    'keywords_file': 'keywords.xlsx',            # File keywords
    'min_delay': 120,      # Delay tối thiểu (giây)
    'max_delay': 300,      # Delay tối đa (giây)
    'min_view_time': 120,  # Thời gian xem tối thiểu
    'max_view_time': 600,  # Thời gian xem tối đa
    'use_adb': False,      # Dùng ADB?
}
```

## 📊 Logs

Tất cả hoạt động được ghi vào `automation.log`:

```
2026-06-04 10:30:15,123 - INFO - 🚀 BẮT ĐẦU AUTOMATION TOOL
2026-06-04 10:30:15,234 - INFO - 🌐 Khởi động Chrome...
2026-06-04 10:30:20,456 - INFO - ✅ Truy cập http://localhost:8000
2026-06-04 10:30:25,789 - INFO - 🔍 Tìm kiếm: Python
```

## 🏗️ Cấu trúc Dự án

```
My-/
├── web                      # HTML website demo
├── automation_tool.py        # Main automation script
├── setup_keywords.py         # Tạo keywords file
├── keywords.xlsx            # Keywords (tạo bằng setup_keywords.py)
├── requirements.txt         # Python dependencies
├── automation.log           # Log file
└── README.md               # File này
```

## 🔧 Khắc phục sự cố

### ChromeDriver không tìm thấy
```bash
# Download từ https://chromedriver.chromium.org/
# Hoặc cài đặt via package manager
pip install webdriver-manager
```

### ADB không kết nối
```bash
# Kiểm tra devices
adb devices

# Restart adb daemon
adb kill-server
adb start-server
```

### Selenium timeout
- Tăng timeout trong code
- Kiểm tra website đã load đầy đủ

## 📝 Ví dụ Workflow

1. **Khởi động** → Mở Chrome → Truy cập website
2. **Tìm kiếm** → Chọn từ khóa random → Gõ → Click tìm kiếm (Delay 2-5 phút)
3. **Xem kết quả** → Cuộn trang → Click vào 2-10 link ngẫu nhiên
4. **Xem chi tiết** → Dừng lại 2-10 phút → Cuộn trang → Quay lại
5. **Lặp lại** → 1-3 vòng tìm kiếm khác nhau

## 🛡️ An toàn

- ✅ Random delays giữa các hành động
- ✅ Hành động chuột tự nhiên (Bezier curve)
- ✅ User-Agent mặc định
- ✅ Không sử dụng headless mode

## 📚 Tài liệu Thêm

- [Selenium Documentation](https://www.selenium.dev/documentation/)
- [Android ADB](https://developer.android.com/tools/adb)
- [Scrcpy](https://github.com/Genymobile/scrcpy)

## 📄 License

MIT License

## 👤 Author

quangnguyenft-dev

---

**Lưu ý:** Tool này chỉ để kiểm thử ứng dụng của bạn.
