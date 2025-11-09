from selenium import webdriver
from selenium.webdriver.common.by import By
import os


driver = webdriver.Firefox()
driver.get("https://www.filesampleshub.com/format/document/doc")
location = os.getcwd()

ops = webdriver.FirefoxOptions()
ops.set_preference("browser.download.folderList",2)
ops.set_preference("browser.download.dir",location)

driver.find_element(By.XPATH, "//li[1]//a[1]").click()