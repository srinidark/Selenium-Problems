# Task: Download and save captcha image from a form (non-functional demo is fine).


from selenium import webdriver
from selenium.webdriver.common.by import By
import requests
import time
import os

# Start browser
driver = webdriver.Firefox()
driver.maximize_window()

# Load a page that has a captcha image (example placeholder)
driver.get("https://www.irctc.co.in/nget/train-search")
time.sleep(5)  # wait for page to load fully

# Sample logic: if captcha image is present, download it
try:
    # Replace with actual selector if you're using another page
    captcha_image = driver.find_element(By.XPATH, "//img[contains(@src, 'captcha')]")
    img_url = captcha_image.get_attribute("src")

    print("Image URL:", img_url)

    # Send HTTP GET request to image URL
    response = requests.get(img_url)

    if response.status_code == 200:
        with open("captcha_image.png", "wb") as f:
            f.write(response.content)
        print("✅ Captcha image downloaded and saved as 'captcha_image.png'")
    else:
        print("❌ Failed to download captcha image. Status:", response.status_code)

except Exception as e:
    print("⚠️ Captcha image not found or error occurred:", str(e))

driver.quit()