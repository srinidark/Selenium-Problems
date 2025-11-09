import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.implicitly_wait(10)
driver.get("https://nts.prod.netflixpartners.com/")
driver.maximize_window()
# username = "imsri@amazon.com"
# password = "Imsri@321"
#
# driver.find_element(By.ID, "username").send_keys(username)
# driver.find_element(By.ID, "continue-action").click()
#
# time.sleep(3)
#
# driver.find_element(By.ID,"password").send_keys(password)
# driver.find_element(By.ID, "continue-action").click()
# time.sleep(20)
#
# driver.find_element(By.XPATH,"//span[@id='button-1182-btnInnerEl']").click()
# esn = driver.find_elements(By.XPATH,"//div[@class='grid-item-esn-txt'']")
#
# device = "AMAFTVFFC=00000000000000000000000000006542"       #ENTER YOUR DEVICE ESN
#
# # for e in esn :
# #     if e.text == device:

