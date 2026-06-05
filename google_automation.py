#!/usr/bin/env python3
"""
Google Search Automation Tool
Tìm kiếm tự động trên Google với anti-detection
"""

import time
import random
import logging
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc

# ==================== LOGGING ====================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('google_automation.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# ==================== CONFIG ====================
CONFIG = {
    'keywords_file': 'keywords.xlsx',
    'min_delay': 300,        # 5 phút
    'max_delay': 600,        # 10 phút
    'min_view_time': 180,    # 3 phút xem bài
    'max_view_time': 600,    # 10 phút xem bài
    'iterations': 3,         # Số lần chạy
    'language': 'vi',        # Ngôn ngữ
}

# ==================== UTILITIES ====================

def random_delay(min_sec=None, max_sec=None):
    """Delay ngẫu nhiên"""
    min_sec = min_sec or CONFIG['min_delay']
    max_sec = max_sec or CONFIG['max_delay']
    delay = random.uniform(min_sec, max_sec)
    logger.info(f"⏳ Delay {delay:.1f}s ({delay/60:.1f} phút)")
    time.sleep(delay)
    return delay

def read_keywords_from_excel(filename):
    """Đọc từ khóa từ Excel"""
    try:
        from openpyxl import load_workbook
        workbook = load_workbook(filename)
        worksheet = workbook.active
        keywords = []
        
        for row in worksheet.iter_rows(min_row=2, values_only=True):
            if row[0]:
                keywords.append(str(row[0]).strip())
        
        logger.info(f"✅ Đọc {len(keywords)} từ khóa từ Excel")
        return keywords if keywords else ['python', 'javascript', 'web development']
    except Exception as e:
        logger.warning(f"⚠️ Lỗi đọc Excel: {e}")
        return ['python', 'javascript', 'web development', 'api', 'database']

def random_user_agent():
    """Random User-Agent"""
    agents = [
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36',
        'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    ]
    return random.choice(agents)

# ==================== GOOGLE AUTOMATION ====================

class GoogleAutomation:
    def __init__(self):
        self.driver = None
        self.wait = None
        self.keywords = read_keywords_from_excel(CONFIG['keywords_file'])
    
    def start_browser(self):
        """Khởi động Chrome với anti-detection"""
        logger.info("🌐 Khởi động Undetected Chrome...")
        
        options = uc.ChromeOptions()
        
        # Anti-detection flags
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-gpu')
        options.add_argument('--window-size=1920,1080')
        options.add_argument(f'user-agent={random_user_agent()}')
        
        # Language
        options.add_argument(f'--lang={CONFIG["language"]}')
        
        try:
            self.driver = uc.Chrome(options=options, version_main=None)
            self.wait = WebDriverWait(self.driver, 15)
            
            logger.info("✅ Chrome khởi động thành công")
            logger.info("🌐 Truy cập Google...")
            self.driver.get("https://www.google.com")
            
            time.sleep(random.uniform(3, 7))
            
        except Exception as e:
            logger.error(f"❌ Lỗi khởi động: {e}")
            raise
    
    def search_keyword(self, keyword):
        """Tìm kiếm từ khóa trên Google"""
        logger.info(f"🔍 Tìm kiếm: {keyword}")
        
        try:
            # Tìm search box
            search_box = self.wait.until(
                EC.presence_of_element_located((By.NAME, "q")),
                "Search box không tìm thấy"
            )
            
            # Delay trước click
            time.sleep(random.uniform(1, 3))
            search_box.click()
            time.sleep(random.uniform(0.5, 1.5))
            
            # Clear search box
            search_box.clear()
            time.sleep(random.uniform(0.2, 0.5))
            
            # Gõ từng ký tự (giả mạo người dùng)
            for char in keyword:
                search_box.send_keys(char)
                time.sleep(random.uniform(0.05, 0.15))
            
            logger.info(f"✍️ Đã gõ: {keyword}")
            time.sleep(random.uniform(2, 4))
            
            # Nhấn Enter tìm kiếm
            search_box.send_keys(Keys.RETURN)
            logger.info("🔎 Bấm Enter tìm kiếm")
            
            time.sleep(random.uniform(3, 6))
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Lỗi tìm kiếm: {e}")
            return False
    
    def view_results(self):
        """Xem kết quả tìm kiếm"""
        logger.info("👀 Xem kết quả tìm kiếm...")
        
        try:
            time.sleep(random.uniform(2, 4))
            
            # Cuộn trang để xem kết quả
            scrolls = random.randint(2, 4)
            for i in range(scrolls):
                scroll_height = random.randint(300, 600)
                self.driver.execute_script(f"window.scrollBy(0, {scroll_height})")
                logger.info(f"📜 Cuộn {i+1}/{scrolls}")
                time.sleep(random.uniform(1, 3))
            
            # Lấy danh sách links
            links = self.driver.find_elements(
                By.CSS_SELECTOR, 
                "a[href*='http']:not([href*='google.com'])"
            )
            
            if links:
                # Chọn ngẫu nhiên 2-5 link
                num_clicks = random.randint(2, min(5, len(links)))
                selected_links = random.sample(links[:10], min(num_clicks, len(links[:10])))
                
                for idx, link in enumerate(selected_links):
                    try:
                        link_text = link.text[:50] if link.text else "Link"
                        link_url = link.get_attribute('href')
                        
                        logger.info(f"📄 Link {idx+1}/{num_clicks}: {link_text}")
                        
                        # Mở link trong tab mới
                        self.driver.execute_script(f"window.open('{link_url}');")
                        time.sleep(random.uniform(1, 2))
                        
                        # Chuyển sang tab mới
                        self.driver.switch_to.window(self.driver.window_handles[-1])
                        
                        # Đợi trang load
                        time.sleep(random.uniform(2, 4))
                        
                        # Xem trang (3-10 phút)
                        view_time = random.uniform(
                            CONFIG['min_view_time'],
                            CONFIG['max_view_time']
                        )
                        logger.info(f"⏱️ Xem trang {view_time/60:.1f} phút")
                        
                        # Cuộn trang khi xem
                        page_scrolls = int(view_time / 30)
                        for _ in range(page_scrolls):
                            scroll_h = random.randint(200, 400)
                            self.driver.execute_script(f"window.scrollBy(0, {scroll_h})")
                            time.sleep(random.uniform(10, 20))
                        
                        # Đóng tab
                        self.driver.close()
                        self.driver.switch_to.window(self.driver.window_handles[0])
                        
                        time.sleep(random.uniform(2, 4))
                        
                    except Exception as e:
                        logger.warning(f"⚠️ Lỗi xem link: {e}")
                        # Quay lại tab chính
                        if len(self.driver.window_handles) > 1:
                            self.driver.close()
                            self.driver.switch_to.window(self.driver.window_handles[0])
            else:
                logger.warning("⚠️ Không tìm thấy links")
        
        except Exception as e:
            logger.error(f"❌ Lỗi xem kết quả: {e}")
    
    def run(self):
        """Chạy automation"""
        logger.info("="*60)
        logger.info("🚀 GOOGLE SEARCH AUTOMATION - ANTI-DETECTION")
        logger.info("="*60)
        logger.info(f"⏰ Bắt đầu: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        try:
            self.start_browser()
            
            for iteration in range(CONFIG['iterations']):
                logger.info(f"\n📊 VÒNG {iteration + 1}/{CONFIG['iterations']}")
                
                # Chọn keyword ngẫu nhiên
                keyword = random.choice(self.keywords)
                
                # Delay lớn trước tìm kiếm (5-10 phút)
                if iteration > 0:
                    random_delay(CONFIG['min_delay'], CONFIG['max_delay'])
                
                # Tìm kiếm
                if self.search_keyword(keyword):
                    # Xem kết quả
                    self.view_results()
                else:
                    logger.warning("⚠️ Tìm kiếm thất bại, chuyển keyword khác")
            
            logger.info("\n✅ HOÀN THÀNH")
            logger.info(f"⏰ Kết thúc: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        except Exception as e:
            logger.error(f"❌ Lỗi: {e}")
            import traceback
            traceback.print_exc()
        
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Dọn dẹp"""
        if self.driver:
            try:
                self.driver.quit()
                logger.info("🔌 Đóng Chrome")
            except:
                pass

# ==================== ENTRY POINT ====================

if __name__ == "__main__":
    try:
        automation = GoogleAutomation()
        automation.run()
    except KeyboardInterrupt:
        logger.info("\n⚠️ Người dùng dừng chương trình")
    except Exception as e:
        logger.error(f"❌ Lỗi chạy: {e}")
        import traceback
        traceback.print_exc()
