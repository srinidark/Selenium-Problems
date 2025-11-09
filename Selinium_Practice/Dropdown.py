import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Firefox()

driver.get("https://www.automationtesting.co.uk/dropdown.html")

dropdownm = Select(driver.find_element(By.ID, 'cars'))

# dropdownm.select_by_visible_text("BMW")
# dropdownm.select_by_index(2)
# dropdownm.select_by_value("mercedes")

# alloptions = dropdownm.options
#
# print(len(alloptions))
#
# for i in alloptions:
#     print(i.text)

options = driver.find_elements(By.XPATH,"//select[@id='cars']//option")

print(len(options))