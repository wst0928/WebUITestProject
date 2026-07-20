import pytest
from tools import Tools


@pytest.fixture(scope="function")
def driver():
    driver = Tools.get_driver()
    yield driver
    Tools.quit_driver()