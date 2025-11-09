import time

from selenium import  webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://text-compare.com/")
driver.maximize_window()
text1 = driver.find_element(By.ID, "inputText1").send_keys("ssssssssss")
text2 = driver.find_element(By.ID, "inputText2")

act = ActionChains(driver)

act.key_down(Keys.CONTROL).send_keys("a").perform()
act.key_down(Keys.CONTROL).send_keys("c").perform()
# act.key_down(Keys.TAB).key_up(Keys.TAB).perform()
text2.click()
act.key_down(Keys.CONTROL).send_keys("v").perform()
