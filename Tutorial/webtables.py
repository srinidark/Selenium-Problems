from selenium import webdriver

from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://cosmocode.io/automation-practice-webtable/")
browser.maximize_window()
browser.execute_script("window.scrollTo(0,700)")