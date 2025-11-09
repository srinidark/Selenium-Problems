# Task: Search "headphones", print top 5 product names and prices.
# import time
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Firefox()
# driver.get("https://www.amazon.in/")
# driver.find_element(By.XPATH, "//input[@id='twotabsearchtextbox']").send_keys("airphones")
# time.sleep(2)


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
#
# # Setup Chrome WebDriver
# driver = webdriver.Firefox()
# driver.maximize_window()
#
# # Step 1: Open Amazon India
# driver.get("https://www.amazon.in")
# time.sleep(2)
#
# # Step 2: Search for "yoga mat"
# search_box = driver.find_element(By.ID, "twotabsearchtextbox")
# search_box.send_keys("yoga mat")
# search_box.send_keys(Keys.RETURN)
#
# time.sleep(3)  # Wait for results to load
#
# # Step 3: Get product names and prices
# titles = driver.find_elements(By.XPATH, "//span[@class='a-size-medium a-color-base a-text-normal']")
# prices = driver.find_elements(By.XPATH, "//span[@class='a-price-whole']")
#
# # Step 4: Print top 5 results
# print("Top 5 Yoga Mat Results:\n")
#
# for i in range(5):
#     try:
#         name = titles[i].text
#         price = prices[i].text
#         print(f"{i+1}. {name} - ₹{price}")
#     except IndexError:
#         print(f"{i+1}. Not enough results.")
#         break
#
# # Step 5: Close the browser
# driver.quit()

driver = webdriver.Firefox()
driver.get("https://www.amazon.in/")
driver.maximize_window()
search = driver.find_element(By.ID, "twotabsearchtextbox")
search.send_keys("airphone")
search.send_keys(Keys.RETURN)
time.sleep(2)

