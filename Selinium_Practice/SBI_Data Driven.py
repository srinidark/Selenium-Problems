import time

from selenium import webdriver
import openpyxl
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import XL_Utils

driver = webdriver.Firefox()
driver.get("https://www.sbisecurities.in/calculators/fd-calculator")
driver.maximize_window()


file = "/home/ANT.AMAZON.COM/imsri/sbi.xlsx"
rows = XL_Utils.getRowCount(file,"Sheet1")
print(rows)

for r in range(2,rows+1):
    invest = XL_Utils.readdata(file,"Sheet1",r,1)
    years = XL_Utils.readdata(file,"Sheet1",r,2)
    interest = XL_Utils.readdata(file,"Sheet1",r,3)
    frequency = XL_Utils.readdata(file,"Sheet1",r,4)
    expected = XL_Utils.readdata(file,"Sheet1",r,5)
    # print(type(expected))
    driver.find_element(By.ID, "input_fd_investment").send_keys(invest)
    driver.find_element(By.NAME, "years").send_keys(years)
    driver.find_element(By.ID, "input_interest").send_keys(interest)
    Select(driver.find_element(By.ID, "frequency")).select_by_visible_text(frequency)
    driver.find_element(By.XPATH, "//button[@class='btn btn-primary']").click()

    result = driver.find_element(By.XPATH, "//span[@style='color:green;font-size:20px;']").text
    # print(type(result))
    if result.strip() == expected.strip():
        print("Test passed")
        XL_Utils.writedata(file,"Sheet1",r,7,"passed")
        XL_Utils.greencolor(file,"Sheet1",r,7)
    else:
        print("failed")
        XL_Utils.writedata(file,"Sheet1",r,7,"failed")
        XL_Utils.redcolor(file,"Sheet1",r,7)

    # time.sleep(2)
    driver.refresh()

driver.close()




