from lib2to3.pgen2.driver import Driver

from attr import attributes
from selenium import webdriver

from selenium.webdriver.common.by import By

browser = webdriver.Firefox()
browser.get("https://www.saucedemo.com/")
username = "standard_user"
password = "secret_sauce"

login_url = "https://www.saucedemo.com/"

browser.get(login_url)

username_field = browser.find_element(By.ID, value="user-name")
password_field = browser.find_element(By.ID, value="password")

username_field.send_keys(username)
password_field.send_keys(password)

login_button = browser.find_element(By.ID, value="login-button")

assert not login_button.get_attribute("disabled")

login_button.click()
success_element = browser.find_element(By.ID, value="shopping_cart_container")