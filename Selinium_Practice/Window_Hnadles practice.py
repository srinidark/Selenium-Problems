import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://testautomationpractice.blogspot.com/")
driver.implicitly_wait(5)

search = driver.find_element(By.ID, "Wikipedia1_wikipedia-search-input").send_keys("selenium")
driver.find_element(By.XPATH, "//input[@type='submit']").click()

results = driver.find_elements(By.XPATH, "//div[@id='wikipedia-search-result-link']//a")

print(f"num of results we got {len(results)}")

for i in results:
    print(i.text)
    i.click()

win = driver.window_handles

print("=====================================================================================")

print(f"num of tabs we got : {len(win)}")
print(win)

print("=====================================================================================")
for window in win:
    driver.switch_to.window(window)
    print(driver.title)
    time.sleep(1)

mainwindow = win[0]

for i in win[1:]:
    driver.switch_to.window(i)
    driver.close()

driver.switch_to.window(mainwindow)


