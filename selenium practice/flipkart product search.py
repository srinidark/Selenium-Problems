# Task: Search “laptop” on Flipkart, collect product names, ratings, and prices.

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


driver = webdriver.Firefox()
driver.get("https://www.flipkart.com/")
driver.maximize_window()
search = driver.find_element(By.CLASS_NAME, "Pke_EE")
search.send_keys("laptop")
search.send_keys(Keys.RETURN)

products = driver.find_elements(By.CLASS_NAME, "KzDlHZ")
prices = driver.find_elements(By.CLASS_NAME, "Nx9bqj _4b5DiR")
ratings = driver.find_elements(By.CLASS_NAME, "XQDdHH")

print("list of products:")


for i in range(min(len(products), len(prices))):
    name = products[i].text
    price = prices[i].text
    rating = ratings[i].text

    print(f"{i + 1}. name :{name}\n   Price: {price}\n   Rating: {rating}\n")

driver.quit()


# for i in range(min(len(name), len(price))):
#     name = name[i].text
#     price = price[i].text
#     rating = ratings[i].text
#
#     print(f"{i+1} name:{name}\n, price:{price}\n ratingd:{rating}\n")


driver.quit()





#
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# import time
#
# # Setup browser
# driver = webdriver.Firefox()
# driver.maximize_window()
#
# # Open Flipkart
# driver.get("https://www.flipkart.com")
# time.sleep(3)
#
# # Close the login popup
# try:
#     close_btn = driver.find_element(By.XPATH, "//button[contains(text(),'✕')]")
#     close_btn.click()
# except:
#     pass
#
# # Search for "laptop"
# search_box = driver.find_element(By.NAME, "q")
# search_box.send_keys("laptop")
# search_box.send_keys(Keys.RETURN)
# time.sleep(4)
#
# # Collect data from the results
# products = driver.find_elements(By.XPATH, '//div[@class="_1AtVbE"]//div[@class="_4rR01T"]')
# prices = driver.find_elements(By.XPATH, '//div[@class="_1AtVbE"]//div[@class="_30jeq3 _1_WHN1"]')
# ratings = driver.find_elements(By.XPATH, '//div[@class="_1AtVbE"]//div[@class="_3LWZlK"]')
#
# # Store and print the results
# print("Top Laptop Results:\n")
#
# for i in range(min(len(products), len(prices))):
#     name = products[i].text
#     price = prices[i].text
#     rating = ratings[i].text if i < len(ratings) else "No rating"
#
#     print(f"{i + 1}. {name}\n   Price: {price}\n   Rating: {rating}\n")



