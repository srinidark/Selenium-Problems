import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
time.sleep(5)
driver.find_element(By.XPATH, "//a[@href='http://www.orangehrm.com']").click()

time.sleep(3)
windowID = driver.window_handles
# parent = windowID[0]
# child = windowID[1]

# print("parent is :", parent)
# print("child is: ", child)
# driver.switch_to.window(windowID[0])

for winID in windowID:
    driver.switch_to.window(winID)
    print(driver.title)