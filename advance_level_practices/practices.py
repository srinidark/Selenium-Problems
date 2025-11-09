# Question: Write a script to open Chrome browser and navigate to "https://www.example.com"

from selenium import webdriver

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By


def open_browser():
    service = Service('path_to_chromedriver')
    driver = webdriver.Chrome(service=service)
    driver.get("https://www.google.com")
    return driver


# Question: Create a function to fill out a login form

def login_form(driver, username, password):
    username_field = driver.find_element(By.ID, "username")
    password_field = driver.find_element(By.ID, "password")

    username_field.send_keys(username)
    password_field.send_keys(password)

    submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()
