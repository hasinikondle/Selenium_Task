
import pytest


@pytest.fixture
def launch():
    from selenium.webdriver import Chrome,ChromeOptions
    opts = ChromeOptions()
    opts.add_experimental_option("detach",True)
    driver=Chrome(opts)
    driver.get("https://practicetestautomation.com/practice-test-login/")
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.close()