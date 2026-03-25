class LoginPage:
    def __init__(self,driver):
        self.driver = driver

    def email_textfield(self,un):
        self.driver.find_element("name","email").send_keys(un)


    def password_textfield(self,pwd):
        self.driver.find_element("name","pass").send_keys(pwd)

    def submit_button(self):
        self.driver.find_element("xpath","//div[@aria-label='Log in']").click()

