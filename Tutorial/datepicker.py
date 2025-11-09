import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from datetime import datetime, timedelta

from selenium.webdriver.support.select import Select

browser = webdriver.Firefox()
url = "https://demo.automationtesting.in/Datepicker.html"
browser.get(url)
browser.find_element(By.ID, value="datepicker2").click()
time.sleep(1)
current_date = datetime.now()
print(current_date)

next_day = current_date + timedelta(days=1)
print(next_day)
Next_day = (str(next_day.day))
print(Next_day)

current_month = datetime.now().month
current_year = current_date.year

next_month = (current_month % 12) + 1
next_month_year = f"{next_month}/{current_year}"
month_dropdown = browser.find_element(By.CSS_SELECTOR, value="select[title='Change the month']")
select = Select(month_dropdown)
select.select_by_value(str(next_month_year))
time.sleep(1)
year_dropdown = browser.find_element(By.CSS_SELECTOR, value="select[title='Change the year']")
select = Select(year_dropdown)
select.select_by_visible_text("2024")
browser.find_element(By.LINK_TEXT, value="1").click()
time.sleep(2)