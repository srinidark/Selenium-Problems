import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://testautomationpractice.blogspot.com/")
search = driver.find_element(By.ID, "Wikipedia1_wikipedia-search-input").send_keys("selenium")
driver.find_element(By.CLASS_NAME, "wikipedia-search-button").click()
title = []
time.sleep(2)
results = driver.find_elements(By.CSS_SELECTOR, "#Wikipedia1_wikipedia-search-results a")


for link in results:
    link.click()
    time.sleep(1)

windows = driver.window_handles

for tabs in windows:
    driver.switch_to.window(tabs)
    print("The title is : ", driver.title)