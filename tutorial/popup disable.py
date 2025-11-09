from selenium import webdriver
from selenium.webdriver.chrome.service import Service

ops = webdriver.FirefoxOptions()
ops.add_argument("--disable-notifications")

driver = webdriver.Firefox(options=ops)

driver.get("https://whatmylocation.com/")
