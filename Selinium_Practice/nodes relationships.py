from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://money.rediff.com/gainers/bse/daily/groupa")

parent = driver.find_element(By.XPATH, "//a[normalize-space()='Tips Music']/self::a").text
print(parent)

driver.close()