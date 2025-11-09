from selenium import webdriver
browser = webdriver.Firefox()
browser.get("https://www.google.com/")
title = browser.title.upper()
print((title))
browser.quit()