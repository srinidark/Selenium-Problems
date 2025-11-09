import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://testautomationpractice.blogspot.com/")
driver.implicitly_wait(5)


table = driver.find_elements(By.XPATH, "//table[@id='taskTable']//tr")
print(len(table))

try :
    for r in range(2,len(table)+1):
        name = driver.find_element(By.XPATH, "//table[@id='taskTable']//tr["+str(r)+"]//td[1]").text
        if name == "Firefox":
            print(driver.find_element(By.XPATH, "//table[@id='taskTable']//tr["+str(r)+"]//td[2]").text)

except:
    None


driver.close()