import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://the-internet.herokuapp.com/drag_and_drop")
browser.maximize_window()
time.sleep(1)
source_element = browser.find_element(By.ID, value="column-a")
destination_element = browser.find_element(By.ID, value="column-b")
actions = ActionChains(browser)
actions.drag_and_drop(destination_element,source_element).perform()
time.sleep(2)
browser.quit()
