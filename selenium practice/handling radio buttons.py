# Task: Select a gender option from a form like https://demoqa.com/automation-practice-form

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://demoqa.com/automation-practice-form")
browser.maximize_window()
radio = browser.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()

selected = browser.find_element(By.XPATH, "//label[@for='gender-radio-1']").is_selected()
print("is gender is selected:",selected)
browser.quit()
