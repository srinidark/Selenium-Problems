# Task: Automate picking a date from https://demoqa.com/date-picker
import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://demoqa.com/date-picker")
driver.maximize_window()

driver.find_element(By.ID, "datePickerMonthYearInput").click()
year = driver.find_element(By.CLASS_NAME, "react-datepicker__year-select").send_keys("2002")
month = driver.find_element(By.CLASS_NAME, "react-datepicker__month-select").send_keys("April")
date = driver.find_element(By.XPATH, "//div[@aria-label='Choose Monday, April 22nd, 2002']").click()

selected_date = driver.find_element(By.ID, "datePickerMonthYearInput").get_attribute("value")
print(f"The one who I loved was born on : {selected_date}")


driver.find_element(By.ID, "dateAndTimePickerInput").click()
driver.find_element(By.CLASS_NAME, "react-datepicker__year-read-view--down-arrow").click()
time.sleep(1)

year_time = driver.find_element(By.CLASS_NAME, "react-datepicker__year-option").send_keys("2002")
month_time = driver.find_element(By.CLASS_NAME, "react-datepicker__month-read-view--selected-month").send_keys("October")
date_time = driver.find_element(By.XPATH, "//div[@aria-label='Choose Tuesday, October 29th, 2002']").click()
time_time = driver.find_element(By.XPATH, "//li[normalize-space()='18:00']").click()
time.sleep(2)
driver.quit()