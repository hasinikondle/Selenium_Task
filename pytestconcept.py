#real time example on pytest + markers

import pytest
from selenium.webdriver import Chrome, ChromeOptions

opts = ChromeOptions()
opts.add_experimental_option("detach", True)

@pytest.mark.parametrize("un,pwd", [
    ("student", "Password123"),
    ("stduent", "Password123"),
    ("student", "incorrect")
])
def test_login(un, pwd):
    driver = Chrome(options=opts)
    driver.get("https://practicetestautomation.com/practice-test-login/")
    driver.maximize_window()
    driver.implicitly_wait(10)

    driver.find_element("id", "username").send_keys(un)
    driver.find_element("id", "password").send_keys(pwd)


    driver.find_element("xpath", "//button[text()='Submit']").click()

    url = "https://practicetestautomation.com/logged-in-successfully/"

    try:
        assert driver.current_url == url
        print("Test case passed")
    except:
        driver.save_screenshot("defectdemo.png")
        print("Test case failed")

    driver.quit()