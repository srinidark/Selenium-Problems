import time

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.implicitly_wait(10)

driver.get("https://translate.google.co.in/?sl=auto&tl=en&op=translate")
driver.find_element(By.XPATH, "//textarea[@class='er8xn']").send_keys("hello world")

act = ActionChains(driver)
act.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
act.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()

driver.find_element(By.XPATH, "//div[@class='usGWQd']").click()
time.sleep(2)
act.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()