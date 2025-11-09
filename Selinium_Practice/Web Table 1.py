from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

driver.get("https://testautomationpractice.blogspot.com/")

rows = driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr")

# print(f"length of the row: {rows}")

column = driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr//th")
# print(f"no of column in the table: {column}")


for r in range(2, len(rows)+1):
    author = driver.find_element(By.XPATH, "//table[@name='BookTable']//tr["+str(r)+"]//td[2]").text
    if author == "Amod":
        book = driver.find_element(By.XPATH, "//table[@name='BookTable']//tr["+str(r)+"]//td[1]").text
        price = driver.find_element(By.XPATH, "//table[@name='BookTable']//tr["+str(r)+"]//td[4]").text

        print(book, "            ", author, "           ", price)




# ==================================================================
for r in range(2, rows+1):
    for c in range(1,column):
        data = driver.find_element(By.XPATH, "//table[@name='BookTable']/tbody/tr["+str(r)+"]/td["+str(c)+"]").text
        print(data, end="        ")
    print()
# ======================================================================
# name = driver.find_elements(By.XPATH, "//table[@name='BookTable']//td[3]")
# for i in name:
#     print(i.text)
# =======================================================================

# table = driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr//td")
# for i in table:
#     print(i.text)




driver.close()
