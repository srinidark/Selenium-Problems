import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://demo.automationtesting.in/Frames.html")
driver.find_element(By.LINK_TEXT, "Iframe with in an Iframe").click()
time.sleep(3)

outerframe = driver.find_element(By.XPATH, "//iframe[@src='MultipleFrames.html']")
driver.switch_to.frame(outerframe)

inner = driver.find_element(By.XPATH, "//iframe[@src='SingleFrame.html']")
driver.switch_to.frame(inner)

driver.find_element(By.XPATH, "//input[@type='text']").send_keys("MENAKA")