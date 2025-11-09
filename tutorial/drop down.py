from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Firefox()

driver.get("https://www.opencart.com/index.php?route=account/register ")

country=Select(driver.find_element(By.ID, "input-country"))
all_counytry = country.options
print(len(all_counytry))