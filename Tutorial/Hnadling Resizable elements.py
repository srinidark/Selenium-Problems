import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://demo.automationtesting.in/Resizable.html")
resizable_element = browser.find_element(By.XPATH, value="//div[@class='ui-resizable-handle ui-resizable-se ui-icon ui-icon-gripsmall-diagonal-se']")
initialsize_element = browser.find_element(By.XPATH, value="//div[@id='resizable']")
initial_size = initialsize_element.size
print("initialsize:", initial_size)
time.sleep(2)
action_chains = ActionChains(browser)
action_chains.click_and_hold(resizable_element).move_by_offset(xoffset=100,yoffset=100).release().perform()
resizable_element_size = initialsize_element.size
print("resizable_element_size:",resizable_element_size)
time.sleep(1)
browser.quit()