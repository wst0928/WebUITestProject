class Tools:
    driver = None

    @classmethod
    def get_driver(cls):
        if cls.driver is None:
            from selenium import webdriver
            from selenium.webdriver.chrome.service import Service
            from webdriver_manager.chrome import ChromeDriverManager

            service = Service(ChromeDriverManager().install())
            cls.driver = webdriver.Chrome(service=service)
            cls.driver.maximize_window()
        return cls.driver

    @classmethod
    def quit_driver(cls):
        if cls.driver:
            cls.driver.quit()
            cls.driver = None

    @classmethod
    def random_phone(cls):
        import random
        second = random.choice([3, 5, 7, 8, 9])
        rest = "".join([str(random.randint(0,9)) for _ in range(9)])
        return f"1{second}{rest}"

    @classmethod
    def random_password(cls):
        return "Aa123456"

    @classmethod
    def random_idcard(cls):
        import random
        import datetime

        area = "110101"
        start = datetime.date(1970, 1, 1)
        end = datetime.date(2000, 12, 31)
        days = (end - start).days
        birth = start + datetime.timedelta(days=random.randint(0, days))
        birth_str = birth.strftime("%Y%m%d")
        seq = f"{random.randint(10, 999):03d}"
        body = area + birth_str + seq

        weights = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
        check_chars = "10X98765432"
        total = sum(int(body[i]) * weights[i] for i in range(17))
        check = check_chars[total % 11]
        return body + check