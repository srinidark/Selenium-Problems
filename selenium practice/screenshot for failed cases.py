# Task: Take a screenshot only if a test fails (great for test automation).
import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

try:
    driver.get("https://www.flipkart.com/")
    driver.maximize_window()
    time.sleep(3)
    # driver.find_element(By.CLASS_NAME, "_30XB9F").click()
    search = driver.find_element(By.CLASS_NAME, "Pke_EE")
    search.send_keys("poco")
    search.send_keys(Keys.RETURN)
    time.sleep(2)
    driver.find_element(By.XPATH, "non_existing_elements").click()

except Exception as e :
    print("taking screenshot for test failed cases:")
    screenshot_path = "failed_code.png"
    driver.save_screenshot(screenshot_path)
    print(f"screenshot saved as {screenshot_path}")
    print("Exception:", e)


driver.quit()