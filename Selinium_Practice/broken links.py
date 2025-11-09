from itertools import count

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()


driver.get("http://www.deadlinkcity.com/")

links = driver.find_elements(By.TAG_NAME, "a")
print(len(links))
count = 0

for link in links:
    url = link.get_attribute("href")

    try:
        res = requests.head(url)

    except:
        None

    if res.status_code >= 400:
        print(url,"is broken link")
        count+=1
    else:
        print(url, "is valid url")

print("total number of broken links: ", count)