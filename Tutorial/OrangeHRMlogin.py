import time

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()

browser.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
time.sleep(3)
browser.find_element(By.XPATH, value="//input[@placeholder='Username']").send_keys("Admin")
browser.find_element(By.XPATH, value="//input[@placeholder='Password']").send_keys("admin123")
browser.find_element(By.XPATH, value="//button[normalize-space()='Login']").click()

exp_tite = browser.title
actual_title = "OrangeHRMs"

if exp_tite == actual_title:
    print("located correct website")
else:
    print("you are entering in the wrong website")