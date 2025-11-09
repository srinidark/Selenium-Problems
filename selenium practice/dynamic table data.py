# Task: Go to https://demo.seleniumeasy.com/table-search-filter-demo.html
# Search by name and extract the matching row.


from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# driver = webdriver.Firefox()
# driver.maximize_window()
# driver.get("https://www.w3schools.com/howto/howto_js_filter_table.asp")
# time.sleep(2)
#
# # Type search term in filter input
# search_term = "Island"
# input_box = driver.find_element(By.ID, "myInput")
# input_box.send_keys(search_term)
# time.sleep(1)
#
# # Extract rows that remain visible
# rows = driver.find_elements(By.XPATH, "//table[@id='myTable']/tbody/tr")
# print(f"Rows matching '{search_term}':")
# for row in rows:
#     if row.is_displayed():
#         print(row.text)
#
# driver.quit()

driver = webdriver.Firefox()
driver.get("http://www.w3schools.com/howto/howto_js_filter_table.asp")
search = driver.find_element(By.ID, "myInput")
search.send_keys("Island")
time.sleep(1)
rows = driver.find_elements(By.XPATH, "  //table[@id='myTable']/tbody/tr")

print("rows matching from search items:")
for row in rows:
    if row.is_displayed():
        print(row.text)

