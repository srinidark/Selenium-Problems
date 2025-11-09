from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://testautomationpractice.blogspot.com/")


Rows = len(driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr"))
colums =  len(driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr[1]//th"))

print("No of Rows :", Rows)
print("No of Colums:", colums)

print("finding no or Rows and no of Columns---------------------------")


for r in range(2, Rows+1):
    for c in range(1, colums+1):
        data = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr["+str(r)+"]/td["+str(c)+"]").text
        print(data, end="       ")
    print()



# for r in range(2,Rows+1):
#     for c in range(1, colums+1):
