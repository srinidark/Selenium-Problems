from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://www.wikipedia.org/")

links = driver.find_elements(By.TAG_NAME, "a")

# for i in links:
#     name = i.get_attribute("href")
#     print(name)
#
# print(len(links))


for i in links:
    res = i.get_attribute("href")
    print(res)

print(len(links))

driver.close()