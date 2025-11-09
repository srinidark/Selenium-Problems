import time

from selenium import webdriver
from selenium.webdriver.common.by import By
browser = webdriver.Firefox()
browser.get("https://formstone.it/components/checkbox/")
browser.maximize_window()
browser.find_element(By.ID, value="checkbox-1").click()
browser.find_element(By.ID, value="checkbox-2").click()

time.sleep(3)

browser.close()