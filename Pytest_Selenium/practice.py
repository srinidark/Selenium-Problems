from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time


def click_shadow_root_checkbox(driver):
    try:
        # Wait for the captcha container to be present
        captcha_container = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "nlp-auth0-v2-captcha"))
        )

        # Access first shadow root
        shadow_root1 = driver.execute_script('return arguments[0].shadowRoot', captcha_container)

        # Get the iframe
        iframe = shadow_root1.find_element(By.CSS_SELECTOR, "iframe")

        # Switch to iframe
        driver.switch_to.frame(iframe)

        # Access second shadow root (within iframe)
        body_element = driver.find_element(By.TAG_NAME, "body")
        shadow_root2 = driver.execute_script('return arguments[0].shadowRoot', body_element)

        # Find and click the checkbox
        checkbox = shadow_root2.find_element(By.CSS_SELECTOR, "input[type='checkbox']")

        # Wait for checkbox to be clickable
        time.sleep(2)  # Adding a small delay for stability

        # Click using JavaScript (more reliable for shadow DOM)
        driver.execute_script("arguments[0].click();", checkbox)

        # Alternative click methods if JavaScript click doesn't work:
        # Method 1: Regular click
        # checkbox.click()

        # Method 2: Action chains
        # ActionChains(driver).move_to_element(checkbox).click().perform()

        print("Successfully clicked the checkbox!")

    except Exception as e:
        print(f"An error occurred: {str(e)}")
    finally:
        # Switch back to default content
        driver.switch_to.default_content()


# Example usage:
"""
driver = webdriver.Chrome()  # or your preferred browser
driver.get("your_website_url")
click_shadow_root_checkbox(driver)
"""
