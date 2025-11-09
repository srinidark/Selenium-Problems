from itertools import count

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Setup the driver
driver = webdriver.Firefox()
driver.get("https://quotes.toscrape.com")
driver.maximize_window()

time.sleep(2)  # Let the page load

print("Quotes containing the word 'peace':\n")

while True:
    # Get all quote elements
    quotes = driver.find_elements(By.CLASS_NAME, "quote")

    for quote in quotes:
        text = quote.find_element(By.CLASS_NAME, "text").text
        if "The person" in text.lower():
            print(text)

    # Try to go to the next page
    try:
        next_button = driver.find_element(By.XPATH, '//li[@class="next"]/a')
        next_button.click()
        time.sleep(1)
    except:
        print("\nNo more pages.")
        break

# Close browser
driver.quit()