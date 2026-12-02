from selenium import webdriver
import time

c_opt = webdriver.ChromeOptions()
c_opt.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=c_opt)

driver.get("https://demowebshop.tricentis.com/login")

time.sleep(2)

driver.maximize_window()

# Click Register
driver.find_element('link text', 'Register').click()

time.sleep(2)

# Click Login
driver.find_element('link text', 'Log in').click()

time.sleep(2)