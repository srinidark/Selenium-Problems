import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://demo.nopcommerce.com/register?returnUrl=%2F")

# IS_DISPLAYED()
# ele = driver.find_element(By.XPATH, "//img[@alt='Picture for category Apparel']")
# print(ele.is_displayed())


#IS_SELECTED()
male = driver.find_element(By.XPATH, "//input[@id='gender-male']")
female = driver.find_element(By.XPATH, "//input[@id='gender-female']")
print(male.is_selected())
print(female.is_selected())

male.click()
print("AFTER CLICKING RADIO BUTTONS...........")
time.sleep(2)
print(male.is_selected())
print(female.is_selected())
