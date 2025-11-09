import time

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
url = "https://the-internet.herokuapp.com/javascript_alerts"
browser.get(url)
browser.maximize_window()

Alert_button = browser.find_element(By.XPATH, value="//button[normalize-space()='Click for JS Prompt']")
Alert_button.click()

alert = browser.switch_to.alert
alert_text = alert.text
print(alert_text)
time.sleep(3)
alert.send_keys("here is srini")
alert.accept()

