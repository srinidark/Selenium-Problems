import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://testautomationpractice.blogspot.com/")

days = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")

# for i in days:
#     i.click()
#     time.sleep(2)
#
# for i in days:
#     i.click()


# for i in days:
#     day = i.get_attribute('id')
#     if day == 'monday'or day == 'friday':
#         i.click()

# for i in days:
#     value=i.get_attribute('id')
#     if value == day:
#         i.click()


# CLICK LAST FEW OF THE CHECK BOXES

# for i in range(len(days)-3, len(days)):
#     days[i].click()


# CLICK FIRST 2 OF THE CHECK BOXES

# for i in range(len(days)):
#     if i<2:
#         days[i].click()


# CLEARING ALL THE CHECKBOXES

for i in days:
    i.click()

for i in days:
    if i.is_selected():
        i.click()

