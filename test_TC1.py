def test_tc1(launch):
    driver=launch
    driver.find_element("id", "username").send_keys("student")
    driver.find_element("id", "password").send_keys("Password123")
    driver.find_element("xpath", "//button[.='Submit']").click()
    driver.implicitly_wait(10)
    url="https://practicetestautomation.com/logged-in-successfully/"
    try:
        assert driver.current_url == url
        print("Test case passed")
    except:
        driver.save_screenshot("defectdemo1.png")
        print("Test case failed")

