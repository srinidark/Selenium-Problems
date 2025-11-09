# Task: Use https://demoqa.com/droppable to drag one element into another.
import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://demoqa.com/droppable")
driver.maximize_window()
time.sleep(3)

select_element = driver.find_element(By.ID, "draggable")
source_element = driver.find_element(By.ID, "droppable")

action = ActionChains(driver)
action.drag_and_drop(select_element, source_element).perform()
time.sleep(2)
driver.quit()