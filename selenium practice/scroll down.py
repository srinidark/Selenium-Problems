# Task: Use JavaScript scroll to reach the bottom of a long page.
import time

from selenium import webdriver

driver = webdriver.Firefox()
driver.get("https://clay.global/blog/web-design-guide/long-scrolling-websites")
driver.maximize_window()
driver.execute_script("window.scrollTo(0,document.body.scrollHeight);")
time.sleep(1)
driver.quit()
