from selenium import webdriver
driver = webdriver.Firefox()

driver.get("https://demo.nopcommerce.com/")
cookies = driver.get_cookies()
print(len(cookies))


# for c in cookies:
#     print(c.get('name'), ":", c.get('value'), ":", c.get('domain'))
# ADDING NEW COOKIE

driver.add_cookie({'name':'srini', 'value':'lusukoothi'})
cookies = driver.get_cookies()
print(len(cookies))

for c in cookies:
    print(c)

# DELETING SPECIFIC COOKIE

driver.delete_cookie('srini')
cookies = driver.get_cookies()
print(len(cookies))

for c in cookies:
    print(c)

# DELETING ALL COOKIES

driver.delete_all_cookies()
cookies = driver.get_cookies()
print(len(cookies))

driver.close()