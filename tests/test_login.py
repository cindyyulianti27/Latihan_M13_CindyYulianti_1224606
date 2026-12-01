import os
import requests
from dotenv import load_dotenv
from selenium import webdriver
from pages.login_page import LoginPage

# Membaca konfigurasi dari file .env
load_dotenv()

# Mengambil nilai variabel environment
BASE_URL = os.getenv("BASE_URL")
TEST_USER = os.getenv("TEST_USER")
TEST_PASS = os.getenv("TEST_PASS")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"


# Health Check: memastikan aplikasi dapat diakses
def health_check():
    r = requests.get(f"{BASE_URL}/login.html", timeout=10)
    assert r.status_code == 200, "Aplikasi tidak siap!"

    print("Health Check: Aplikasi dapat diakses!")


# Pengujian login menggunakan Selenium
def test_login_berhasil():
    # Memastikan aplikasi siap sebelum test
    health_check()

    # Mengatur browser Chrome
    options = webdriver.ChromeOptions()

    if HEADLESS:
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)

    try:
        login = LoginPage(driver)

        # Membuka halaman login dan melakukan login
        login.open(BASE_URL + "/login.html")
        login.login(TEST_USER, TEST_PASS)

        # Memastikan login berhasil masuk ke dashboard
        assert "dashboard.html" in driver.current_url

        print("Login berhasil!")

    finally:
        driver.quit()
