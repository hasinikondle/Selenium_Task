# webpage in side another webpage is called a frame

from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://demoapps.qspiders.com/ui/frames/multiple?sublist=2")
driver.maximize_window()
driver.implicitly_wait(10)
#signup
frame=driver.find_element("xpath","(//iframe[@class='w-full h-96'])[1]")
driver.switch_to.frame(frame)
driver.find_element("id","email").send_keys("hasini@gmail.com")
driver.find_element("id","password").send_keys("Hasini123")
driver.find_element("id","confirm-password").send_keys("Hasini123")
driver.find_element("id","submitButton").click()
driver.switch_to.default_content()

# login  frame
frame2 = driver.find_element("xpath","(//iframe[@class='w-full h-96'])[2]")
driver.switch_to.frame(frame2)
driver.find_element("id","username").send_keys("hasini@gmail.com")
driver.find_element("id","password").send_keys("Hasini123")
driver.find_element("id","submitButton").click()

# driver.switch_to.default_content()