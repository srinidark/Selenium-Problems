from selenium import webdriver
import os
driver = webdriver.Firefox()
driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
driver.get_screenshot_as_file(os.getcwd()+"//ssss.png")