from selenium import webdriver
ops = webdriver.FirefoxOptions()
driver = webdriver.Firefox(options=ops)

driver = webdriver.Firefox()
driver.get("https://www.flipkart.com/")
print(driver.title)
print(driver.current_url)
