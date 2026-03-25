from POM1.loginpage import LoginPage

def test_TC1(launch):
    driver = launch
    login = LoginPage(driver)
    login.email_textfield("has@gmail.com")
    login.password_textfield("1234")
    login.submit_button()
