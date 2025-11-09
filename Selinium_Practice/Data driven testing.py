import time

from selenium import webdriver
import openpyxl
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

import XL_Utils

driver = webdriver.Firefox()
driver.get("https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html")
driver.maximize_window()
driver.implicitly_wait(10)
file = "/home/ANT.AMAZON.COM/imsri/datadriven.xlsx"

rows = XL_Utils.getRowCount(file,"Sheet1")

# READING VALUES FROM XL FILE

for r in range(2,rows+1):
    principle = XL_Utils.readdata(file,"Sheet1",r,1)
    interest = XL_Utils.readdata(file,"Sheet1",r,2)
    per1 = XL_Utils.readdata(file,"Sheet1",r,3)
    per2 = XL_Utils.readdata(file,"Sheet1",r,4)
    frequency = XL_Utils.readdata(file,"Sheet1",r,5)
    expected = XL_Utils.readdata(file,"Sheet1",r,6)

    # ADDING THE XL VALUES TO THE APPLICATION

    driver.find_element(By.ID, "principal").send_keys(principle)
    driver.find_element(By.ID, "interest").send_keys(interest)
    driver.find_element(By.ID, "tenure").send_keys(per1)

    # days = Select(driver.find_element(By.XPATH, "//select[@id='tenurePeriod']"))
    # days.select_by_visible_text(per2)
    # freq = Select(driver.find_element(By.ID, "frequency"))
    # freq.select_by_visible_text(frequency)

    driver.find_element(By.XPATH, "//img[@src='https://images.moneycontrol.com/images/mf_revamp/btn_calcutate.gif']").click()

    exp = driver.find_element(By.XPATH, "//span[@id='resp_matval']").text

    if float(exp) == float(expected):
        print("Test Passed")
        XL_Utils.writedata(file,"Sheet1",r,8)
        XL_Utils.greencolor(file,"Sheet1",r,8)
    else:
        print("Test Failed")
        XL_Utils.writedata(file,"Sheet1",r,8)
        XL_Utils.redcolor(file,"Sheet1",r,8)


        driver.find_element(By.XPATH, "//img[@class='PL5']").click()
        time.sleep(2)

driver.close()






