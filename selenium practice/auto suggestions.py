from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Setup Chrome driver
driver = webdriver.Firefox()
driver.get("https://www.google.com")
driver.maximize_window()
time.sleep(2)

# Accept cookies if needed (skip if not shown)
try:
    driver.find_element(By.ID, "L2AGLb").click()  # ID may vary by region
except:
    pass

# Type 'Che' into search box
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Che")
time.sleep(2)

# Wait and find all auto-suggestions
suggestions = driver.find_elements(By.XPATH, "//ul[@role='listbox']//li//span")

# Loop through suggestions to find "Chennai"
for suggestion in suggestions:
    if suggestion.text.strip().lower() == "chennai":
        suggestion.click()
        print("✅ Clicked on: Chennai")
        break

# Optional: Wait to see result
time.sleep(3)
driver.quit()




