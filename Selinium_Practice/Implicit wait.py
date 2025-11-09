import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.implicitly_wait(5)

# driver.get("https://www.amazon.com/")
# driver.find_element(By.XPATH, "//button[@class='a-button-text']").click()
# search = driver.find_element(By.ID, "twotabsearchtextbox").send_keys("poco m3 b")
# driver.find_element(By.XPATH, "//div[@aria-label='poco m3 pro 5g']").click()
# time.sleep(2)
# driver.find_element(By.XPATH, "//input[@data-action-type='DISMISS']").click()


# SAUCE DEMO APPLICATION

driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
carts = driver.find_elements(By.XPATH, "//button[@class='btn btn_primary btn_small btn_inventory ']")
print(len(carts))

items = driver.find_elements(By.CLASS_NAME, "inventory_item")

for item in items:
    price_text = item.find_element(By.CLASS_NAME, 'inventory_item_price').text
    price = float(price_text.replace("$", ""))

    if price<20.00:
        item.find_element(By.CLASS_NAME, "btn_inventory ").click()