# write a script to launch amazon,flipcart,facebook

s = input("Enter the application name:")
from selenium.webdriver import Chrome,ChromeOptions
opts = ChromeOptions()
opts.add_experimental_option("detach",True)
driver = Chrome(opts)
if s == 'amazon':

    driver.get("https://www.amazon.in/")
elif s == 'flipcart':

    driver.get("https://www.flipkart.com/")
elif s == 'facebook':

    driver.get("https://www.facebook.com/")
