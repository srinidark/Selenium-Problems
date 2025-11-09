
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Firefox()

day = int(input("enter a date:"))

driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.find_element(By.XPATH, "//input[@id='dob']").click()

month = Select(driver.find_element(By.XPATH, "//select[@data-handler='selectMonth']"))
month.select_by_visible_text("Apr")

year = Select(driver.find_element(By.XPATH, "//select[@data-handler='selectYear']"))
year.select_by_visible_text("2002")


date = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']//tbody//tr//td//a")

for i in date:
    if i == day:
        i.click()
        break