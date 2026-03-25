def test_tc3(launch):
    driver=launch
    driver.find_element("id", "username").send_keys("student")
    driver.find_element("id", "password").send_keys("password")
    driver.find_element("xpath", "//button[.='Submit']").click()
    driver.implicitly_wait(10)
    url="https://practicetestautomation.com/logged-in-successfully/"
    try:
        assert driver.current_url == url
        print("Test case passed")
    except:
        driver.save_screenshot("defectdemo3.png")
        print("Test case failed")

