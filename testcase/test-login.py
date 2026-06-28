import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


# 自动安装 driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("http://121.43.169.97:8081/")
driver.maximize_window()
driver.find_element(By.LINK_TEXT,"有奖注册").click()
driver.find_element(By.ID,"phone").send_keys("10000523389")
driver.find_element(By.ID,"password").send_keys("Aa123456")
driver.find_element(By.ID,"verifycode").send_keys("8888")
driver.find_element(By.ID,"get_phone_code").click()
time.sleep(2)
driver.find_element(By.ID,"phone_code").send_keys("666666")
driver.find_element(By.CLASS_NAME,"lg-btn").click()
time.sleep(2)
result = driver.find_element(By.CSS_SELECTOR, "div.reg-step-last > h1").text
print(result)
assert "注册成功" in result
time.sleep(2)

driver.quit()