from selenium import webdriver

# Initialize Firefox with headed mode (no headless)
options = webdriver.FirefoxOptions()
options.headless = False  # Make sure the browser runs in GUI mode

driver = webdriver.Firefox(options=options)
driver.get("https://nts.prod.netflixpartners.com/")

# Continue your automation steps
