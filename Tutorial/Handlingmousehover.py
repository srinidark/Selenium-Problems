import time

from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://demo.automationtesting.in/Datepicker.html")
browser.maximize_window()

browser.find_element(By.XPATH, value="//a[normalize-space()='SwitchTo']").click()
time.sleep(1)

browser.find_element(By.XPATH, value="//a[normalize-space()='Frames']").click()
time.sleep(2)

browser.find_element(By.XPATH, value="//a[normalize-space()='Widgets']").click()
time.sleep(1)

browser.find_element(By.XPATH, value="//a[normalize-space()='Slider']").click()