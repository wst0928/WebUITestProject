import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC

class Tools:
    driver =None

    @classmethod
    def get_driver(cls):
        if cls.driver is None:
            service = Service(ChromeDriverManager().install())
            cls.driver = webdriver.Chrome(service=service)

            #driver.get("http://121.43.169.97:8081/")
            cls.driver.maximize_window()
            cls.driver.implicitly_wait(10)

        return cls.driver

    @classmethod
    def quit_driver(cls):
        if cls.driver is not None:
            time.sleep(2)
            cls.driver.quit()
        #置空操作
            cls.driver = None

if __name__ == '__main__':
    driver = Tools.get_driver()
    driver.get("http://www.baidu.com")
    Tools.quit_driver()