import time

from selenium.webdriver.common.by import By

from tools import Tools
from page.page_login import PageLogin
from page.page_fund import PageFund
from base.page_base import BasePage


class PageOpenAccount(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.im_open = (By.LINK_TEXT, "立即开通")
        self.name = (By.NAME, "realname")
        self.idcard = (By.NAME, "card_id")
        self.sub_btn = (By.CSS_SELECTOR, '[value="确认提交"]')
        #立即开通
        self.im_btn = (By.CSS_SELECTOR, ".btn.ng-scope")
        #成功结果
        self.result = (By.CSS_SELECTOR, "body")

    def open_url(self):
        self.driver.get(BASE_URL+"/commom/member/login")

    def open_account(self):
        #开户操作
        self.base_click(self.im_open)
        self.base_input(self.name, "陈某")
        self.base_input(self.idcard, Tools.random_idcard())
        self.base_click(self.sub_btn)
        self.base_click(self.im_btn)

    def get_result(self):
        ele = self.base_find(self.result)
        return ele.text







