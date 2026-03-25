import pytest
from selenium.webdriver import Chrome,ChromeOptions
opts = ChromeOptions()
opts.add_experimental_option("detach",True)

@pytest.fixture
def launch():
    driver=Chrome(opts)
    driver.get("https://www.facebook.com/")
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.close()