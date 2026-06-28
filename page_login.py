from selenium.webdriver.common.by import By
from tools import Tools

class PageLogin(object):
    def __init__(self):
        self.driver = Tools.get_driver()
        self.username = (By.ID, "keywords")
        self.password = (By.ID, "password")
        self.login_button = (By.ID, "login-btn")

    def open_url(self):
        self.driver.get("")
    def login(self):
        self.driver.find_element(*self.username).send_keys("admin")
        self.driver.find_element(*self.password).send_keys("123456")
        self.driver.find_element(*self.login_button).click()

if __name__ == '__main__':
    page = PageLogin()
    page.open_url()
    page.login()

