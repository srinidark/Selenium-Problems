from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://www.jqueryscript.net/demo/Price-Range-Slider-jQuery-UI/")

min = driver.find_element(By.XPATH, "//span[@class='ui-slider-handle ui-corner-all ui-state-default'][@style='left: 0%;']")
max = driver.find_element(By.XPATH, "//span[@class='ui-slider-handle ui-corner-all ui-state-default'][@style='left: 100%;']")

print(min.location)
print(max.location)

act = ActionChains(driver)
act.drag_and_drop_by_offset(min,100,0).perform()
act.drag_and_drop_by_offset(max,-50,0).perform()

print(min.location)
print(max.location)