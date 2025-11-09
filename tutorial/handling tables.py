import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
time.sleep(2)
driver.find_element(By.XPATH, "//input[@placeholder='Username']").send_keys("Admin")
driver.find_element(By.XPATH, "//input[@placeholder='Password']").send_keys("admin123")
driver.find_element(By.XPATH, "//button[@type='submit']").click()
time.sleep(2)
driver.find_element(By.XPATH, "//li[1]//a[1]//span[1]").click()
time.sleep(2)

rows = driver.find_elements(By.XPATH, "//div[@role='columnheader']")
print(len(rows))

for i in range(1, rows+1):
    status = driver.find_element(By.XPATH, "")