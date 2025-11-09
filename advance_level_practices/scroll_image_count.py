import time
from selenium.webdriver.common.by import By

from selenium import  webdriver

driver = webdriver.Firefox()
driver.get("https://www.toptal.com/developers/blog")
driver.maximize_window()
time.sleep(2)

lazy_images = set()

scroll_times = 7

for i in range(scroll_times):
    driver.execute_script("window.scrollBy(0,600);")
    time.sleep(2)
    images = driver.find_elements(By.TAG_NAME, "img")

    for img in images:
        src = img.get_attribute("src")
        if src and src.startswith("http"):
            lazy_images.add(src)

print(f"total unique images after loading : {len(lazy_images)}")

for i,link in enumerate(lazy_images, start=1):
    print(f"{i}, {link}")

driver.quit()