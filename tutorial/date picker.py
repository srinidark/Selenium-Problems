from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v136.fed_cm import click_dialog_button

driver = webdriver.Firefox()

driver.get("https://jqueryui.com/datepicker/")

driver.switch_to.frame(0)

# driver.find_element(By.ID, 'datepicker').send_keys("05/12/2002")

month = "April"
Year = "2024"
date = "22"

driver.find_element(By.ID,"datepicker").click()



while True:
    mon = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-month']").text
    yr = driver.find_element(By.XPATH, "//span[@class='ui-datepicker-year']").text


    if mon == month and yr == Year:
        break
    else:
        driver.find_element(By.XPATH, "//span[@class='ui-icon ui-icon-circle-triangle-w']").click()

dates = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']//tbody//tr//td//a")

for i in dates:
    if i.text == date:
        i.click()