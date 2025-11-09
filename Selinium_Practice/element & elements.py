from selenium import webdriver
from selenium.webdriver.common import by
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://demo.nopcommerce.com/register?returnUrl=%2F")

links = driver.find_elements(By.XPATH, "//div[@class='footer-upper']//a")

print(len(links))

for i in links:
    print(i.text)