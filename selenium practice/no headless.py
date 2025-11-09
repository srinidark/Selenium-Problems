import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options

firefox_options = Options()
# firefox_options.headless = True  # or: firefox_options.add_argument("--headless")
# firefox_options.add_argument("==headless")

firefox_options.add_argument("--headless")
# firefox_options.add_argument("--disable-gpu")
# firefox_options.add_argument("windows-size=1920,1080")

driver=webdriver.Firefox(options=firefox_options)

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
print(driver.title)
driver.switch_to.new_window('window')
driver.get("https://www.orangehrm.com/")
print(driver.title)




# search = driver.find_element(By.ID, "APjFqb")
# search.send_keys("Selenium")
# search.submit()
# time.sleep(5)
#
# first_result = driver.find_element(By.XPATH, "(//h3)[1]")
# print("first_search_result:", first_result)
# driver.quit()