from selenium import webdriver

from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.maximize_window()
browser.get("https://www.selenium.dev/")
browser.switch_to.new_window()
browser.get("https:playwright.dev/")
browser.maximize_window()
number_of_tabs = len(browser.window_handles)
print(number_of_tabs)
tabs_value = browser.window_handles
print(tabs_value)
current_tab = browser.current_window_handle
print((current_tab))
browser.find_element(By.CSS_SELECTOR, value=".getStarted_Sjon").click()

First_tab = browser.window_handles[0]
if current_tab != First_tab:
    browser.switch_to.window(First_tab)
browser.find_element(By.XPATH, value="//span[normalize-space()='Downloads']").click()

