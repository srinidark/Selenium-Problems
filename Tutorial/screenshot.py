import time

from selenium import  webdriver

browser = webdriver.Firefox()
browser.get("https://www.google.com/")
browser.maximize_window()
time.sleep(2)

browser.save_screenshot("homepage.png")

print("screenshot was donr")
browser.quit()