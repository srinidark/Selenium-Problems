from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

browser = webdriver.Firefox()
login_url = "https://the-internet.herokuapp.com/dropdown"
browser.get(login_url)

dropdown_element = browser.find_element(By.ID, value="dropdown")

target_value = "Option 2"

select = Select(dropdown_element)

for option in select.options:
    if option.text == target_value:
        option.click()
        print(f"selected value is {target_value}")
        break
    else:
        print(f"{target_value} is not found")





 # =========================================================================
        # select.select_by_visible_text("Option 2")
        # # select.select_by_value("2")
        # select.select_by_index(1)
        #
        # option_count = len(select.options)

        # ====================================================================================

        # expected_count = 2
        # if option_count == expected_count:
        #     print("test case passed")

        # else:
        #     print("test case failed")
        # =============================================================================