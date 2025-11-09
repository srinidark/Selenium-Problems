import time

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
browser.minimize_window()
time.sleep(3)
browser.find_element(By.CSS_SELECTOR, value="oxd-text oxd-text--p orangehrm-login-forgot-header").click()
time.sleep(5)
browser.back();
time.sleep(5)
browser.forward();
time.sleep(5)
browser.refresh();