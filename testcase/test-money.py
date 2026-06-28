import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.ie.webdriver import WebDriver
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC


# 自动安装 driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("http://121.43.169.97:8081/")
driver.maximize_window()
driver.find_element(By.LINK_TEXT,"有奖注册").click()
driver.find_element(By.ID,"phone").send_keys("19100299089")
driver.find_element(By.ID,"password").send_keys("Aa123456")
driver.find_element(By.ID,"verifycode").send_keys("8888")
driver.find_element(By.ID,"get_phone_code").click()
time.sleep(2)
driver.find_element(By.ID,"phone_code").send_keys("666666")
driver.find_element(By.CLASS_NAME,"lg-btn").click()

#开通资金托管
ele = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CLASS_NAME, "blue"))
)
ele.click()

ele2 = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "realname"))
)
ele2.send_keys("陈届")

driver.find_element(By.NAME, "card_id").send_keys("122301807422011111")
driver.find_element(By.CSS_SELECTOR,'[value="确认提交"]').click()

ele3=WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, ".btn.ng-scope"))
)
ele3.click()
time.sleep(1)
handles=driver.window_handles
driver.switch_to.window(handles[1])
ele4=WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, "body"))
)

result=ele4.text
print(result)
assert "OK" in result

time.sleep(2)
driver.quit()