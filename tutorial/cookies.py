from selenium import webdriver
driver = webdriver.Firefox()

driver.get("https://www.flipkart.com/")
cookies = driver.get_cookies()
print("total cookies:", len(cookies))
# for c in cookies:
#     print(c.get("name"),":",c.get("value"))


driver.add_cookie({"name":"srini","value":"menaka"})
cookies = driver.get_cookies()
print("total added after cookies: ", len(cookies))

driver.delete_cookie("srini")
cookies = driver.get_cookies()
print("total added after cookies: ", len(cookies))
driver.quit()