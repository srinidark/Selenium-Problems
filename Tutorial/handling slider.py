import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://the-internet.herokuapp.com/horizontal_slider")
slider = browser.find_element(By.XPATH, value="//input[@value='0']")
actions = ActionChains(browser)
actions.click_and_hold(slider).move_by_offset(xoffset=20,yoffset=0).release().perform()
time.sleep(2)
browser.quit()