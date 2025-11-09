import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

# MOUSE HOVER
# ======================
# driver.get("https://demo.automationtesting.in/Windows.html")
#
# switch = driver.find_element(By.XPATH, "//a[normalize-space()='SwitchTo']")
# window = driver.find_element(By.XPATH, "//a[@href='Windows.html']")
#
# act =ActionChains(driver)
#
# act.move_to_element(switch).move_to_element(window).click().perform()


# RIGHT CLICK
# =========================

#
# driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
# driver.implicitly_wait(5)
# right = driver.find_element(By.XPATH, "//span[@class='context-menu-one btn btn-neutral']")
#
# act = ActionChains(driver)
# act.context_click(right).perform()
# time.sleep(1)
# driver.find_element(By.XPATH, "//li[@class='context-menu-item context-menu-icon context-menu-icon-edit']").click()
# time.sleep(1)
# newframe = driver.switch_to.alert.accept()
# right = driver.find_element(By.XPATH, "//span[@class='context-menu-one btn btn-neutral']")
# act.context_click(right).perform()
# time.sleep(1)
# driver.find_element(By.XPATH, "//li[@class='context-menu-item context-menu-icon context-menu-icon-cut']").click()
# time.sleep(1)
# newframe = driver.switch_to.alert.accept()
# time.sleep(1)
# driver.close()

# ==========================================================================
# DOUBLE CLICK

# driver.get("https://www.w3schools.com/TAgs/tryit.asp?filename=tryhtml5_ev_ondblclick")
# driver.switch_to.frame(driver.find_element(By.XPATH,"//iframe[@id='iframeResult']"))
# double = driver.find_element(By.XPATH, "//button[@ondblclick='myFunction()']")
# act = ActionChains(driver)
#
# act.double_click(double).perform()

# =========================================================================
# DRAG AND DROP

driver.get("https://the-internet.herokuapp.com/drag_and_drop")

source = driver.find_element(By.ID, "column-a")
target = driver.find_element(By.ID, "column-b")

act = ActionChains(driver)

act.drag_and_drop(source,target).perform()