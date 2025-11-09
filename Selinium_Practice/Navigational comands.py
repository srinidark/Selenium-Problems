import time

from selenium import webdriver

driver = webdriver.Firefox()

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/admin/viewSystemUsers")
driver.get("https://demo.nopcommerce.com/register?returnUrl=%2F")
time.sleep(2)

driver.back()
time.sleep(2)

driver.forward()
time.sleep(1)
driver.refresh()