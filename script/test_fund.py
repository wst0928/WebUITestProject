from page.page_open_account import PageRegister
from tools import Tools
import time


def test_fund(driver):

    # ===== 1. 随机生成账号 =====
    phone = Tools.random_phone()
    pwd = Tools.random_password()
    print(f"=== 新账号: {phone} / {pwd}")

    # ===== 2. 注册新账号（注册完会自动登录，跳转到会员中心） =====
    register = PageRegister(driver)
    register.open("http://121.43.169.97:8081/common/member/reg")
    register.register(phone, pwd, click_link=False)
    time.sleep(2)

    # ===== 3. 点击 .blue 开通资金托管，填写姓名+身份证 =====
    register.open_account(name="陈某", card_id=Tools.random_idcard())
    time.sleep(2)

    # ===== 4. 结果验证 =====
    result = register.get_result()
    print("=== fund result:", result)

    assert "开户成功" in result or "OK" in result