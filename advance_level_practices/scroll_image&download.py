from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import requests
import os

# Setup WebDriver
driver = webdriver.Firefox()
driver.get("https://infinite-scroll.com/demo/full-page/")
driver.maximize_window()
time.sleep(3)

# Create folder for images
if not os.path.exists("downloaded_images"):
    os.makedirs("downloaded_images")

image_links = set()

# Infinite scroll simulation
while len(image_links) < 50:
    # Scroll down by 1000 pixels
    driver.execute_script("window.scrollBy(0, 1000);")
    time.sleep(2)

    # Find images
    # images = driver.find_elements(By.TAG_NAME, "img")
    # for img in images:
    #     src = img.get_attribute("src")
    #     if src and src.startswith("http"):
    #         image_links.add(src)

    print(f"Images found: {len(image_links)}")

# Stop scrolling
print(f"✅ 50 images collected!")

# Download first 5 images
print("⬇️ Downloading first 5 images...")
for i, url in enumerate(list(image_links)[:5], start=1):
    try:
        img_data = requests.get(url).content
        with open(f"downloaded_images/image_{i}.jpg", "wb") as f:
            f.write(img_data)
        print(f"Saved image_{i}.jpg")
    except Exception as e:
        print(f"Error downloading image {i}: {e}")

driver.quit()
print("✅ Done!")

