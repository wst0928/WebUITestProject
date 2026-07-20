from selenium.webdriver.common.by import By
from base.page_base import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class PageFund(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        self.fund_btn = (By.CLASS_NAME, "blue")
        self.realname = (By.NAME, "realname")
        self.card_id = (By.NAME, "card_id")
        self.submit_btn = (By.CSS_SELECTOR, '[value="确认提交"]')
        self.confirm_btn = (By.CSS_SELECTOR, ".btn.ng-scope")

    def open_fund(self):
        self.click(self.fund_btn)

    def submit_fund(self, name, idcard):
        self.send_keys(self.realname, name)
        self.send_keys(self.card_id, idcard)
        self.click(self.submit_btn)

    def confirm_and_get_result(self):

        self.click(self.confirm_btn)

        # 切换窗口
        self.driver.switch_to.window(self.driver.window_handles[1])

        ele = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "body"))
        )

        return ele.text
