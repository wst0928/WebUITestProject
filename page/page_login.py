from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PageLogin:
    def __init__(self, driver):
        self.driver = driver

        self.username = (By.ID, "keywords")
        self.password = (By.ID, "password")
        self.login_button = (By.ID, "login-btn")

    def open(self, url):
        self.driver.get(url)

    def login(self, username="13800001001", password="Aa123456"):

        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username)
        ).send_keys(username)

        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.password)
        ).send_keys(password)

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_button)
        ).click()