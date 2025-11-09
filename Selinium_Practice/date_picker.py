from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from webdriver_manager.core.driver import Driver

driver = webdriver.Firefox()

# METHOD:1

# year = input("enter a year :")
# month = input("enter a month :")
# date= input("enter a date : ")
# driver.get("https://jqueryui.com/datepicker/")
# driver.switch_to.frame(0)
#
# driver.find_element(By.ID, "datepicker").click()
#
#
# while True:
#     expyear = driver.find_element(By.CLASS_NAME, "ui-datepicker-year").text
#     expmonth = driver.find_element(By.CLASS_NAME, "ui-datepicker-month").text
#
#     if expyear == year and expmonth == month:
#         break;
#     else:
#         driver.find_element(By.XPATH, "//span[@class='ui-icon ui-icon-circle-triangle-w']").click()
#
# expdate = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']//a")
#
# for i in expdate:
#     if i.text == date:
#         i.click()


# ============================================================================================
# METHOD :2


driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.implicitly_wait(5)
driver.find_element(By.ID, "dob").click()

month = Select(driver.find_element(By.XPATH, "//select[@class='ui-datepicker-month']")).select_by_value("3")

year = Select(driver.find_element(By.XPATH, "//select[@class='ui-datepicker-year']")).select_by_value("2002")

date = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']//a")

for i in date:
    if i.text == "22":
        i.click()


box = driver.find_element(By.ID, "dob")
print("date you entered on :", box.text)

driver.close()