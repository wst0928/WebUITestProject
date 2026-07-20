import pytest
from page.page_login import PageLogin


class TestLogin:

    @pytest.mark.parametrize("user,pwd,expect", [
        ("13800001001", "Aa123456", "success"),
        ("13800001001", "wrong", "fail"),
        ("", "Aa123456", "fail"),
    ])
    def test_login(self, driver, user, pwd, expect):

        page = PageLogin(driver)
        page.open("http://121.43.169.97:8081/common/member/login")
        page.login(user, pwd)

        import time
        time.sleep(1)  # 等 AngularJS 处理完登录响应

        result = driver.page_source

        print(driver.current_url)
        print(driver.title)

        driver.save_screenshot("debug.png")

        # ✅ 关键断言
        if expect == "success":
            assert "退出" in result
        else:
            # 登录失败后页面仍然显示登录按钮，没有跳转
            assert "立即登录" in result
