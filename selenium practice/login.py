import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
user = "Admin"
password = "admin123"
url = "https://user:password@opensource-demo.orangehrmlive.com/web/index.php/auth/login"
driver.get(url)
driver.maximize_window()
# user = driver.find_element(By.ID, "user-name").send_keys("standard_user")
# password = driver.find_element(By.ID, "password").send_keys("secret_sauce")
# time.sleep(1)
driver.find_element(By.ID, "login-button").click()
# time.sleep(1)
#
# actual_title = driver.find_element(By.CLASS_NAME, "header_label")
# expected_title = driver.find_element(By.CLASS_NAME, "header_label")
#
# if actual_title == expected_title:
#     print("login  was successfull")
#
# else:
#     print("invalid details")