# Trigger and accept/dismiss JS alerts from https://the-internet.herokuapp.com/javascript_alerts
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.maximize_window()
jsalert = driver.find_element(By.XPATH, "//button[@onclick='jsAlert()']").click()
time.sleep(1)
driver.switch_to.alert.accept()
time.sleep(1)
jsconfirm = driver.find_element(By.XPATH, "//button[@onclick='jsConfirm()']").click()
time.sleep(1)
driver.switch_to.alert.dismiss()
jsprompt = driver.find_element(By.XPATH, "//button[@onclick='jsPrompt()']").click()
text = driver.switch_to.alert
text.send_keys("Hi......am sri")
time.sleep(1)
text.accept()
time.sleep(1)

driver.quit()

