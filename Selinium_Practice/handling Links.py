from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://www.wikipedia.org/")

links = driver.find_elements(By.TAG_NAME, "a")

print(len(links))


for i in links:
    href= i.get_attribute("href")
    if href:
        print(href)

driver.close()