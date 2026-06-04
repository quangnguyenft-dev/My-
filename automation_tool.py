#!/usr/bin/env python3
"""
Automation Tool - Test Demo Website
Tự động hóa kiểm thử website tìm kiếm
Hỗ trợ: ADB, Scrcpy, Selenium
"""

import time
import random
import subprocess
import os
import logging
from pathlib import Path
from typing import List, Dict
from datetime import datetime

try:
    import cv2
    import numpy as np
    from PIL import Image
    import pyautogui
    from openpyxl import load_workbook
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
except ImportError as e:
    print(f"❌ Missing dependency: {e}")
    print("Run: pip install -r requirements.txt")
    exit(1)

# ==================== CONFIG ====================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('automation.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

CONFIG = {
    'website_url': 'http://localhost:8000',  # Thay đổi URL website của bạn
    'keywords_file': 'keywords.xlsx',
    'min_delay': 120,  # 2 phút (giây)
    'max_delay': 300,  # 5 phút (giây)
    'min_view_time': 120,  # 2 phút xem bài viết
    'max_view_time': 600,  # 10 phút xem bài viết
    'search_time_min': 360,  # 6 phút
    'search_time_max': 600,  # 10 phút
    'use_adb': False,  # True nếu dùng ADB/Scrcpy
    'adb_device': None,  # Tên device ADB (nếu có)
}

# ==================== UTILITIES ====================

def random_delay(min_sec: int = None, max_sec: int = None) -> float:
    """Delay ngẫu nhiên để tránh phát hiện bot"""
    min_sec = min_sec or CONFIG['min_delay']
    max_sec = max_sec or CONFIG['max_delay']
    delay = random.uniform(min_sec, max_sec)
    logger.info(f"⏳ Delay {delay:.1f}s ({delay/60:.1f} phút)")
    time.sleep(delay)
    return delay

def read_keywords_from_excel(filename: str) -> List[str]:
    """Đọc từ khóa từ file Excel"""
    if not os.path.exists(filename):
        logger.warning(f"⚠️ File {filename} không tìm thấy, dùng keywords mặc định")
        return ['Python', 'JavaScript', 'Web Development', 'API', 'Database']
    
    try:
        workbook = load_workbook(filename)
        worksheet = workbook.active
        keywords = []
        
        for row in worksheet.iter_rows(min_row=2, values_only=True):
            if row[0]:
                keywords.append(str(row[0]).strip())
        
        logger.info(f"✅ Đọc {len(keywords)} từ khóa từ Excel")
        return keywords
    except Exception as e:
        logger.error(f"❌ Lỗi đọc Excel: {e}")
        return ['Python', 'JavaScript']

def random_mouse_move(target_x: int, target_y: int, duration: float = 1.0):
    """Di chuột ngẫu nhiên để giả mạo hành động người dùng"""
    # Thêm jitter nhỏ để tránh di chuột quá thẳng
    current_x, current_y = pyautogui.position()
    
    steps = random.randint(30, 50)
    for i in range(steps):
        # Tính vị trí hiện tại
        progress = i / steps
        x = int(current_x + (target_x - current_x) * progress)
        y = int(current_y + (target_y - current_y) * progress)
        
        # Thêm jitter nhỏ
        x += random.randint(-2, 2)
        y += random.randint(-2, 2)
        
        pyautogui.moveTo(x, y, duration=0.05)

def human_like_click(x: int, y: int, delay_before: float = None, delay_after: float = None):
    """Click giống người dùng thực"""
    if delay_before is None:
        delay_before = random.uniform(0.1, 0.5)
    if delay_after is None:
        delay_after = random.uniform(0.1, 0.5)
    
    time.sleep(delay_before)
    random_mouse_move(x, y, duration=random.uniform(0.3, 0.8))
    pyautogui.click(x, y)
    time.sleep(delay_after)
    logger.info(f"🖱️  Click tại ({x}, {y})")

def scroll_page(duration: float = 5.0, direction: str = 'down'):
    """Cuộn trang ngẫu nhiên"""
    logger.info(f"📜 Cuộn {direction}...")
    scrolls = random.randint(3, 8)
    
    for _ in range(scrolls):
        if direction == 'down':
            pyautogui.scroll(-random.randint(3, 5))
        else:
            pyautogui.scroll(random.randint(3, 5))
        
        time.sleep(random.uniform(0.5, 1.5))

# ==================== SELENIUM AUTOMATION ====================

class SeleniumAutomation:
    def __init__(self, url: str):
        self.url = url
        self.driver = None
        self.wait = None
    
    def start_browser(self):
        """Khởi động trình duyệt"""
        logger.info("🌐 Khởi động Chrome...")
        options = webdriver.ChromeOptions()
        
        # Tùy chọn để giảm phát hiện bot
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)
        
        logger.info(f"✅ Truy cập {self.url}")
        self.driver.get(self.url)
        random_delay(2, 5)
    
    def search_keyword(self, keyword: str):
        """Tìm kiếm từ khóa"""
        logger.info(f"🔍 Tìm kiếm: {keyword}")
        
        try:
            search_input = self.wait.until(
                EC.presence_of_element_located((By.ID, "searchInput"))
            )
            
            # Click vào input
            human_like_click(search_input.location['x'], search_input.location['y'])
            random_delay(1, 3)
            
            # Gõ từ khóa từng ký tự
            for char in keyword:
                pyautogui.typewrite([char], interval=random.uniform(0.1, 0.3))
                random_delay(0.1, 0.3)
            
            logger.info(f"✍️  Đã gõ: {keyword}")
            random_delay(2, 4)
            
            # Click nút tìm kiếm
            search_btn = self.driver.find_element(By.ID, "searchBtn")
            human_like_click(search_btn.location['x'], search_btn.location['y'])
            
            logger.info(f"🔎 Bấm tìm kiếm")
            random_delay(3, 6)
            
        except Exception as e:
            logger.error(f"❌ Lỗi tìm kiếm: {e}")
    
    def view_results(self):
        """Xem kết quả tìm kiếm"""
        logger.info("👀 Xem kết quả...")
        
        try:
            results = self.driver.find_elements(By.CLASS_NAME, "result-item")
            
            if not results:
                logger.warning("⚠️ Không có kết quả")
                return
            
            # Chọn ngẫu nhiên số lượng link để click (2-10)
            num_to_click = random.randint(2, min(10, len(results)))
            selected_results = random.sample(results, min(num_to_click, len(results)))
            
            for idx, result in enumerate(selected_results):
                logger.info(f"📄 Xem kết quả {idx + 1}/{num_to_click}")
                
                # Scroll đến result
                self.driver.execute_script("arguments[0].scrollIntoView(true);", result)
                random_delay(1, 2)
                
                # Click vào result
                human_like_click(
                    result.location['x'] + 50,
                    result.location['y'] + 50
                )
                
                # Xem chi tiết (2-10 phút)
                view_time = random.uniform(
                    CONFIG['min_view_time'],
                    CONFIG['max_view_time']
                )
                logger.info(f"⏱️  Xem chi tiết trong {view_time/60:.1f} phút")
                
                # Cuộn trang khi xem
                scroll_count = int(view_time / 30)  # Cuộn mỗi 30s
                for _ in range(scroll_count):
                    scroll_page(duration=3, direction=random.choice(['up', 'down']))
                    random_delay(20, 40)
                
                # Quay lại
                close_btn = self.driver.find_elements(By.CLASS_NAME, "detail-close")
                if close_btn:
                    human_like_click(
                        close_btn[0].location['x'],
                        close_btn[0].location['y']
                    )
                
                random_delay(3, 5)
        
        except Exception as e:
            logger.error(f"❌ Lỗi xem kết quả: {e}")
    
    def close(self):
        """Đóng trình duyệt"""
        if self.driver:
            self.driver.quit()
            logger.info("🔌 Đóng trình duyệt")

# ==================== ADB/SCRCPY AUTOMATION ====================

class ADBAutomation:
    def __init__(self, device: str = None):
        self.device = device
        self.check_adb()
    
    def check_adb(self):
        """Kiểm tra ADB đã cài đặt"""
        try:
            result = subprocess.run(['adb', 'version'], capture_output=True)
            logger.info("✅ ADB đã cài đặt")
        except FileNotFoundError:
            logger.error("❌ ADB không tìm thấy. Cài đặt: https://developer.android.com/tools/adb")
            raise
    
    def get_devices(self) -> List[str]:
        """Lấy danh sách devices"""
        result = subprocess.run(
            ['adb', 'devices'],
            capture_output=True,
            text=True
        )
        devices = []
        for line in result.stdout.split('\n')[1:]:
            if '\tdevice' in line:
                devices.append(line.split('\t')[0])
        
        logger.info(f"📱 Tìm thấy {len(devices)} devices: {devices}")
        return devices
    
    def tap(self, x: int, y: int, device: str = None):
        """Tap vào tọa độ"""
        dev = device or self.device
        cmd = ['adb']
        if dev:
            cmd.extend(['-s', dev])
        cmd.extend(['shell', 'input', 'tap', str(x), str(y)])
        
        subprocess.run(cmd)
        logger.info(f"📱 Tap ({x}, {y})")
    
    def type_text(self, text: str, device: str = None):
        """Gõ text"""
        dev = device or self.device
        cmd = ['adb']
        if dev:
            cmd.extend(['-s', dev])
        cmd.extend(['shell', 'input', 'text', text])
        
        subprocess.run(cmd)
        logger.info(f"📝 Gõ: {text}")
    
    def swipe(self, x1: int, y1: int, x2: int, y2: int, duration: int = 1000, device: str = None):
        """Vuốt"""
        dev = device or self.device
        cmd = ['adb']
        if dev:
            cmd.extend(['-s', dev])
        cmd.extend(['shell', 'input', 'swipe', str(x1), str(y1), str(x2), str(y2), str(duration)])
        
        subprocess.run(cmd)
        logger.info(f"📱 Vuốt ({x1},{y1}) -> ({x2},{y2})")

# ==================== MAIN AUTOMATION ====================

class AutomationEngine:
    def __init__(self, use_selenium: bool = True):
        self.use_selenium = use_selenium
        self.keywords = read_keywords_from_excel(CONFIG['keywords_file'])
        self.selenium = None
        self.adb = None
    
    def start(self):
        """Bắt đầu automation"""
        logger.info("="*50)
        logger.info("🚀 BẮT ĐẦU AUTOMATION TOOL")
        logger.info("="*50)
        
        try:
            if self.use_selenium:
                self.selenium = SeleniumAutomation(CONFIG['website_url'])
                self.selenium.start_browser()
            
            if CONFIG['use_adb']:
                self.adb = ADBAutomation(CONFIG['adb_device'])
                devices = self.adb.get_devices()
                if not devices:
                    raise Exception("Không tìm thấy device ADB")
            
            self.run_automation()
        
        except Exception as e:
            logger.error(f"❌ Lỗi: {e}")
        
        finally:
            self.cleanup()
    
    def run_automation(self):
        """Chạy automation loop"""
        iterations = random.randint(1, 3)  # Chạy 1-3 vòng
        
        for i in range(iterations):
            logger.info(f"\n📊 VÒNG {i+1}/{iterations}")
            
            # Chọn keyword ngẫu nhiên
            keyword = random.choice(self.keywords)
            
            # Tìm kiếm (6-10 phút)
            search_start = time.time()
            search_duration = random.uniform(
                CONFIG['search_time_min'],
                CONFIG['search_time_max']
            )
            
            logger.info(f"🎯 Tìm kiếm '{keyword}' trong {search_duration/60:.1f} phút")
            
            if self.selenium:
                self.selenium.search_keyword(keyword)
                self.selenium.view_results()
            
            # Delay trước vòng tiếp theo
            if i < iterations - 1:
                random_delay(CONFIG['min_delay'], CONFIG['max_delay'])
        
        logger.info("\n✅ HOÀN THÀNH AUTOMATION")
    
    def cleanup(self):
        """Dọn dẹp"""
        if self.selenium:
            self.selenium.close()
        
        logger.info("🔌 Kết thúc")

# ==================== ENTRY POINT ====================

if __name__ == "__main__":
    engine = AutomationEngine(use_selenium=True)
    engine.start()
