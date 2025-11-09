from itertools import count
from urllib.parse import non_hierarchical

from selenium import webdriver
from selenium.webdriver.common.by import By
import requests as requests

driver = webdriver.Firefox()

driver.get("http://www.deadlinkcity.com/")

all_links = driver.find_elements(By.TAG_NAME, "a")
print("total num of links: ", len(all_links))


count=0

for link in all_links:
    url = link.get_attribute("href")
    try:
        res=requests.head(url)
    except:
        None

    if res.status_code>=400:
        print(url, "is broken link")
        count+=1
    else:
        print(url, "is valid link")

print("total num of broken link is: ", count)
