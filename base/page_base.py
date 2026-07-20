from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open(self, url):
        self.driver.get(url)
        self.driver.maximize_window()

    def find(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )


    def click(self, locator, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()


    def send_keys(self, locator, value, timeout=10):
        element = self.find(locator, timeout)
        element.clear()
        element.send_keys(value)


    def js_click(self, locator, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script("arguments[0].scrollIntoView(true); arguments[0].click();", element)


    def wait_url_change(self, old_url, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: d.current_url != old_url
        )


    def screenshot(self, name="debug"):
        self.driver.save_screenshot(f"{name}.png")


    def quit(self):
        self.driver.quit()