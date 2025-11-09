import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()
driver.get("https://testautomationpractice.blogspot.com/")

# Find and click the links
driver.find_element(By.ID, "Wikipedia1_wikipedia-search-input").send_keys("selenium")
driver.find_element(By.CLASS_NAME, "wikipedia-search-button").click()

time.sleep(2)  # Wait for search results

# Get all the search result links
results = driver.find_elements(By.CSS_SELECTOR, "#Wikipedia1_wikipedia-search-results a")

# Store window handles
# Click each link (this will open in new tabs)
for link in results:
    link.click()
    time.sleep(1)

# Get all window handles after opening all tabs
all_handles = driver.window_handles
# titles = []
#
# # Switch to each tab and get title
# for handle in all_handles:
#     driver.switch_to.window(handle)
#     titles.append(driver.title)
#     print(f"Tab title: {driver.title}")

for tab in all_handles:
    driver.switch_to.window(tab)
    print(driver.title)



# Optional: Close browser
# driver.quit()
