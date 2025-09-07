import json
import time
import random
import requests
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from concurrent.futures import ProcessPoolExecutor
# driver.set_window_position(1100, 0)  # 1920px là màn hình bên phải
# driver.set_window_size(300, 200)
URL = "https://web.facebook.com/yenvy.hadh"
THOI_GIAN_O_LAI = (12, 15)
SO_LUONG_COOKIE = 5  # số lượng cookie cần lưu
MAX_THREAD = 3


def lay_ip():
    try:
        res = requests.get("https://api.ipify.org?format=json", timeout=5)
        return res.json()["ip"]
    except:
        return "unknown_ip"

def tuong_tac1(driver):
    actions = ActionChains(driver)
    for _ in range(random.randint(2, 5)):
        scroll_y = random.randint(100, 800)
        driver.execute_script(f"window.scrollBy(0, {scroll_y});")
        print(f"📜 Cuộn xuống {scroll_y}px")
        time.sleep(random.uniform(1, 2))

    time.sleep(3)

    try:
        links = driver.find_elements(By.TAG_NAME, "a")
        valid_links = [l for l in links if l.get_attribute("href")]
        if valid_links:
            link = random.choice(valid_links)
            driver.execute_script("arguments[0].scrollIntoView();", link)
            print(f"🔗 Click link: {link.get_attribute('href')}")
            link.click()
            time.sleep(5)

        buttons = driver.find_elements(By.TAG_NAME, "button")
        if buttons:
            btn = random.choice(buttons)
            actions.move_to_element(btn).pause(2).click(btn).perform()
            print("🖱️ Đã click 1 nút")
    except:
        pass

    t = random.randint(10,15)
    print(f"⏳ Ở lại trong {t} giây...")
    time.sleep(t)

def luu_cookie_tu_trang(index):
    ten_file = f"cookie_luu{index}.json"
    try:
        chrome_options = Options()
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        driver = webdriver.Chrome(options=chrome_options)
        driver.set_window_position(1100, 0)  # 1920px là màn hình bên phải
        driver.set_window_size(300, 200)
        driver.get(URL)
        time.sleep(15)  # thời gian để đăng nhập thủ công nếu cần

        cookies = driver.get_cookies()
        with open(ten_file, "w") as f:
            json.dump(cookies, f)

        print(f"✅ [{index}] Đã lưu cookie vào '{ten_file}'")
        tuong_tac1(driver)
        driver.quit()
        return ten_file
    except Exception as e:
        print(f"❌ [{index}] Lỗi: {e}")
        return None


def nap_cookie(driver, filename):
    with open(filename, "r") as f:
        cookies = json.load(f)
        for cookie in cookies:
            cookie.pop("sameSite", None)
            cookie["secure"] = True
            try:
                driver.add_cookie(cookie)
            except Exception as e:
                print(f"[⚠️] Lỗi cookie: {e}")


def tuong_tac(driver):
    actions = ActionChains(driver)
    for _ in range(random.randint(2, 5)):
        scroll_y = random.randint(100, 800)
        driver.execute_script(f"window.scrollBy(0, {scroll_y});")
        print(f"📜 Cuộn xuống {scroll_y}px")
        time.sleep(random.uniform(1, 2))

    time.sleep(3)

    try:
        links = driver.find_elements(By.TAG_NAME, "a")
        valid_links = [l for l in links if l.get_attribute("href")]
        if valid_links:
            link = random.choice(valid_links)
            driver.execute_script("arguments[0].scrollIntoView();", link)
            print(f"🔗 Click link: {link.get_attribute('href')}")
            link.click()
            time.sleep(10)

        buttons = driver.find_elements(By.TAG_NAME, "button")
        if buttons:
            btn = random.choice(buttons)
            actions.move_to_element(btn).pause(2).click(btn).perform()
            print("🖱️ Đã click 1 nút")
    except:
        pass

    t = random.randint(*THOI_GIAN_O_LAI)
    print(f"⏳ Ở lại trong {t} giây...")
    time.sleep(t)


def truy_cap(cookie_file):
    ip = lay_ip()
    print(f"\n🌐 IP: {ip} - Cookie: {cookie_file}")
    chrome_options = Options()
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=chrome_options)
    driver.set_window_position(1100, 0)  # 1920px là màn hình bên phải
    driver.set_window_size(300, 200)
    driver.get(URL)
    nap_cookie(driver, cookie_file)

    utm = random.choice([
        "?utm_source=facebook&utm_medium=social&utm_campaign=",
        "?utm_source=google&utm_medium=cpc&utm_campaign=",
        "?utm_source=tiktok&utm_medium=social&utm_campaign=",
        "?utm_source=zalo&utm_medium=chat&utm_campaign=",
        "?utm_source=email&utm_medium=email&utm_campaign=",
    ])
    full_url = URL + utm + "auto_test"
    driver.get(full_url)

    print(f"🚀 Truy cập {full_url}")
    tuong_tac(driver)
    driver.quit()
    print("✅ Kết thúc session.")

#sửa chạy số luồng ở max_thread
def chay_luu_cookie():
    print("💾 Bắt đầu lưu cookie...")
    list_index = range(1, SO_LUONG_COOKIE + 1)
    with ProcessPoolExecutor(max_workers=MAX_THREAD) as executor:
        executor.map(luu_cookie_tu_trang, list_index)
    print("🎉 Hoàn tất lưu cookie!\n")

#sửa chạy luồng ở max worker
def chay_tuong_tac():
    print("🧠 Bắt đầu sử dụng cookie để truy cập...")
    cookie_files = [f"cookie_luu{i}.json" for i in range(1, SO_LUONG_COOKIE + 1)]
    with ProcessPoolExecutor(max_workers=3) as executor:
        executor.map(truy_cap, cookie_files)


if __name__ == "__main__":
    print("== CHỌN CHẾ ĐỘ ==")
    print("1. Lưu cookie (yêu cầu đăng nhập trước khi lưu)")
    print("2. Dùng cookie để truy cập và tương tác")

    lua_chon = input("👉 Nhập 1 hoặc 2: ").strip()

    if lua_chon == "1":
        chay_luu_cookie()
    elif lua_chon == "2":
        chay_tuong_tac()
    else:
        print("❌ Lựa chọn không hợp lệ.")
