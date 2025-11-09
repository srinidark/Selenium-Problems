import time

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Firefox()
driver.get("https://demoqa.com/automation-practice-form")
driver.maximize_window()
driver.find_element(By.ID, "firstName").send_keys("Menaka")
driver.find_element(By.ID, "lastName").send_keys("sri")
driver.find_element(By.ID, "userEmail").send_keys("menakasri@gmail.com")
time.sleep(1)
driver.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()
driver.find_element(By.ID, "userNumber").send_keys("8610830151")
driver.execute_script("window.scrollBy(0, 300)")

driver.find_element(By.ID, "dateOfBirthInput").click()
time.sleep(1)

# Select Year (1998)
year_dropdown = driver.find_element(By.CLASS_NAME, "react-datepicker__year-select")
year_dropdown.send_keys("2002")

# Select Month (July)
month_dropdown = driver.find_element(By.CLASS_NAME, "react-datepicker__month-select")
month_dropdown.send_keys("April")
driver.find_element(By.XPATH, "//div[@aria-label='Choose Monday, April 22nd, 2002']").click()

time.sleep(3)

try:
    # Wait for the subjects input to be clickable
    subjects_input = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "subjectsInput"))
    )

    # Click the input field
    subjects_input.click()

    # Type the subject
    subjects_input.send_keys("English")
    time.sleep(1)  # Wait for suggestions to appear

    # Press ENTER to select the first suggestion
    subjects_input.send_keys(Keys.ENTER)

except Exception as e:
    print(f"Error handling subjects: {e}")

driver.find_element(By.XPATH, "//label[@for='hobbies-checkbox-3']").click()
driver.find_element(By.ID, "currentAddress").send_keys("Karattur medu , Aththaani. Anthiyur")
driver.find_element(By.XPATH, "//button[@id='submit']").click()
time.sleep(3)
