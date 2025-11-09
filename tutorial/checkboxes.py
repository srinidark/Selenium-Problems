from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()


check = driver.find_elements(By.XPATH,"//input[@type='checkbox' and  contains(@id, 'day')]")
print(len(check))

# for i in range(len(check)):
#     check[i].click()
#
# for i in check:
#     i.click()

# for i in check:
#     if i.is_selected():
#         i.click()

for i in range(len(check)):
    if i == 1 :
        check[i].click()