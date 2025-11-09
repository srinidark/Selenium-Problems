import time

from selenium import webdriver
viewports = [(1024,768),(1264,456),(1240,760)]

browser = webdriver.Firefox()
browser.get("https://www.google.com/webhp?hl=en&sa=X&ved=0ahUKEwizibCKmLeOAxX0QUEAHXRNOzgQPAgJ")

try:
    for width,height in viewports:
        browser.set_window_size(width,height)
        time.sleep(5)
finally:
    browser.close()