import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://www.wikipedia.org/")
driver.maximize_window()
time.sleep(2)
all_links = driver.find_elements(By.TAG_NAME, 'a')

print("total href links in this page \n")

for link in all_links:
    href= link.get_attribute("href")
    if href:
        print(href)
driver.quit()