import time

from selenium import webdriver
from selenium.webdriver.common.by import By
driver = webdriver.Firefox()



driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.implicitly_wait(5)

alert = driver.find_element(By.XPATH, "//button[@onclick='jsAlert()']")
alert.click()
driver.switch_to.alert.accept()
print(alert.text)
time.sleep(2)
text = driver.find_element(By.ID, "result")
print(text.text)

confirm = driver.find_element(By.XPATH, "//button[@onclick='jsConfirm()']")
confirm.click()
driver.switch_to.alert.accept()
print(confirm.text)
time.sleep(3)
text = driver.find_element(By.ID, "result")
print(text.text)

prompt = driver.find_element(By.XPATH,"//button[@onclick='jsPrompt()']")
prompt.click()
driver.switch_to.alert.send_keys("Hiii...MENAKA")
print(prompt.text)
driver.switch_to.alert.accept()

time.sleep(2)
text = driver.find_element(By.ID, "result")
print(text.text)

driver.close()