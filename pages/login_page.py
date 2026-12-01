from selenium.webdriver.common.by import By

class LoginPage:
    # Locator
    username = (By.ID, "username")
    password = (By.ID, "password")
    btn_login = (By.CSS_SELECTOR, ".btn-login")

    def __init__(self, driver):
        self.driver = driver

    # Method membuka halaman
    def open(self, url):
        self.driver.get(url)

    # Method login
    def login(self, user, pwd):
        self.driver.find_element(*self.username).send_keys(user)
        self.driver.find_element(*self.password).send_keys(pwd)
        self.driver.find_element(*self.btn_login).click()