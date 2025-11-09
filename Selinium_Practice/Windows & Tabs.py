from selenium import webdriver
driver = webdriver.Firefox()
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.switch_to.window('window')
driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")