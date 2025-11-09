import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
time.sleep(2)
driver.execute_script("window.scrollBy(0,1400)","")
time.sleep(2)
driver.find_element(By.ID, "select2-billing_country-container").click()
time.sleep(2)

countries = driver.find_elements(By.XPATH, "//span[@class='select2-dropdown select2-dropdown--below']//li")
print(len(countries))
for country in countries:
    if country.text == "Benin":
        country.click()
        break;