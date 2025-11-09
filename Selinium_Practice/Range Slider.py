import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://www.jqueryscript.net/demo/Price-Range-Slider-jQuery-UI/")
start = driver.find_element(By.XPATH, "/html/body/div[2]/div[2]//span[1]")
end = driver.find_element(By.XPATH, "/html/body/div[2]/div[2]//span[2]")


print("before moving...............")
print(start.location)
print(end.location)

print("After moving...............")

act = ActionChains(driver)
act.drag_and_drop_by_offset(start,xoffset=100,yoffset=0).perform()
act.drag_and_drop_by_offset(end,xoffset=-200,yoffset=0).perform()

print(start.location)
print(end.location)
time.sleep(2)
driver.quit()
