import time

from selenium import webdriver

driver = webdriver.Firefox()

driver.get("https://www.google.com/")
driver.get("https://www.youtube.com/")
driver.get("https://www.facebook.com/")

driver.back()
time.sleep(1)
driver.back()
time.sleep(1)
driver.forward()
time.sleep(1)
driver.refresh()

driver.close()