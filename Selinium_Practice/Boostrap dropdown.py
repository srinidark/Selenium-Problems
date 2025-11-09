import os

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.implicitly_wait(5)
driver.execute_script("window.scrollBy(0,3000)","")
driver.find_element(By.XPATH, "//span[@id='select2-billing_country-container']").click()
countries = driver.find_elements(By.XPATH, "//ul[@id='select2-billing_country-results']/li")
print(len(countries))

for country in countries:
    if country.text == "Irana":
        country.click()
    else:
        print("country is not available in the dropdown")
        driver.get_screenshot_as_png()
        break

driver.close()



