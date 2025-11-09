import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.implicitly_wait(5)
driver.get("https://www.countries-ofthe-world.com/flags-of-the-world.html")
driver.maximize_window()

# 1.SCROLL DOWN BY PIXEL
# driver.execute_script("window.scrollBy(0,2000)","")
#
# # find the exact position of your page scroll
#
# print(driver.execute_script("return window.pageYOffset;"))
#
# driver.quit()

# =====================================================
# SCROLL DOWN BY FIND ELEMENT

# flag = driver.find_element(By.XPATH, "//img[@src='flags-normal/flag-of-India.png']")
#
# driver.execute_script("arguments[0].scrollIntoView();",flag)
#
# print(driver.execute_script("return window.pageYOffset;"))
# driver.quit()

# ===========================================================

# 3.SCROLL DOWN TILL THE END OF THE PAGE

driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
time.sleep(1)
driver.execute_script("window.scrollBy(0,-document.body.scrollHeight)")