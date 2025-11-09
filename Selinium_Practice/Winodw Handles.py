import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.implicitly_wait(5)
# windowid = driver.current_window_handle
# print(windowid)

driver.find_element(By.LINK_TEXT, "OrangeHRM, Inc").click()

windowIDs = driver.window_handles
# parent = windowIDs[0]
# child = windowIDs[1]
#
# print(parent,child)
#
# driver.switch_to.window(parent)
# print(driver.title)
# time.sleep(2)
# driver.switch_to.window(child)
# print(driver.title)
# driver.close()

for i in windowIDs:
    driver.switch_to.window(i)
    print(driver.title)



# driver.quit()









