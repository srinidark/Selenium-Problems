from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.find_element(By.XPATH, "//button[@onclick='jsPrompt()']").click()


alert = driver.switch_to.alert
print("the test is: ", alert.text)
alert.send_keys("am sri")
alert.accept()
result = driver.find_element(By.ID, "result")
print(result.text)