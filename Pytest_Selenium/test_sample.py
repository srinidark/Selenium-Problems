import pytest
from selenium import webdriver

@pytest.mark.sri
@pytest.fixture(scope="module")
def browser():
    driver = webdriver.Firefox()
    driver.get("https://www.redbus.in/railways")
    print(driver.title)
    driver.close()

def test_eee(browser):
    print("111111111111")



def test_eee1(browser):
    print("222222222222")

@pytest.mark.usefixtures("browser")
class Test_redbus():
    def test_launch(self):
        self.driver = webdriver.Firefox()
        # self.driver.get("https://www.redbus.in/railways")