import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://www.google.com/webhp?hl=en&sa=X&ved=0ahUKEwizibCKmLeOAxX0QUEAHXRNOzgQPAgJ")
driver.maximize_window()
search = driver.find_element(By.ID, "APjFqb")
search.send_keys("Selenium python")
search.send_keys(Keys.ENTER)
time.sleep(5)
try:
    human = driver.find_element(By.CLASS_NAME, "recaptcha-checkbox-border")
    human.click()

except:
    pass

titles = driver.find_element(By.CLASS_NAME, "LC20lb MBeuO DKV0Md")
print(f"The headings are : {titles.text}")


# driver.quit()