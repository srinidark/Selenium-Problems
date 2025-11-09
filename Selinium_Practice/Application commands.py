from selenium import webdriver

driver = webdriver.Firefox()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
title = driver.title
print(title)
print(driver.current_url)
print(driver.page_source)
driver.close()
