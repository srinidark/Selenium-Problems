from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Set up the Chrome driver
driver = webdriver.Firefox()
driver.maximize_window()

# Step 1: Open Google
driver.get("https://www.google.com")
time.sleep(2)  # wait for page to load

# Step 2: Accept cookies if popup appears (optional)
try:
    consent_btn = driver.find_element(By.XPATH, "//button[text()='Accept all']")
    consent_btn.click()
except:
    pass  # if button not found, continue

# Step 3: Find the search box and enter the query
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium with Python tutorial")
search_box.send_keys(Keys.RETURN)

time.sleep(2)  # wait for results

# Step 4: Print the first result's title
try:
    first_result = driver.find_element(By.XPATH, "(//h3)[1]")  # h3 is usually the title
    print("Top result title:")
    print(first_result.text)
except:
    print("No search results found.")

# Step 5: Close the browser
driver.quit()

