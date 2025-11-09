import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
#MOUSE HOVER

driver.get("https://www.navattic.com/blog/interactive-demo-suggestions")
product = driver.find_element(By.XPATH, "//span[normalize-space()='Product']")
act = ActionChains(driver)
act.move_to_element(product).click().perform()
launchpad = driver.find_element(By.XPATH, "//p[normalize-space()='Launchpad']")
act.move_to_element(launchpad).click().perform()
time.sleep(1)
driver.switch_to.new_window()
#DOUBLE CLICK

driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
right = driver.find_element(By.XPATH, "//span[@class='context-menu-one btn btn-neutral']")
act.context_click(right).perform()
time.sleep(2)

driver.find_element(By.XPATH, "//li[@class='context-menu-item context-menu-icon context-menu-icon-quit']").click()
time.sleep(1)
driver.switch_to.alert.accept()
time.sleep(1)
driver.switch_to.new_window()



driver.get("https://www.plus2net.com/javascript_tutorial/ondblclick-demo.php")
double = driver.find_element(By.XPATH, "//input[@type='button']")
act.double_click(double).click().perform()