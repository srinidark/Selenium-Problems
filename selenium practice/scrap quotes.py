# Task: Scrape quotes that include a specific keyword from https://quotes.toscrape.com
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://quotes.toscrape.com/page/2/")
driver.maximize_window()
time.sleep(2)
print("These are the keywords of this page:\n")

while True:
    quotes = driver.find_elements(By.CLASS_NAME, "quote")

    for quote in quotes:
        text = quote.find_element(By.CLASS_NAME, "text").text
        if "good friends" in text.lower():
            print(text)

    try:
        next = driver.find_element(By.XPATH, '//li[@class="next"]/a')
        next.click()
        time.sleep(1)
    except:
        print("done there is no more pages")
        break

driver.quit()
