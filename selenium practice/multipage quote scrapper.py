from selenium import webdriver
from selenium.webdriver.common.by import By
import time


# # Setup browser
# driver = webdriver.Firefox()
# driver.maximize_window()
# driver.get("https://quotes.toscrape.com")
# time.sleep(2)
#
# all_quotes = []
#
# # Loop through all pages
# while True:
#     quotes = driver.find_elements(By.CLASS_NAME, "quote")
#
#     for quote in quotes:
#         text = quote.find_element(By.CLASS_NAME, "text").text
#         author = quote.find_element(By.CLASS_NAME, "author").text
#         tags_elements = quote.find_elements(By.CLASS_NAME, "tag")
#         tags = [tag.text for tag in tags_elements]
#
#         all_quotes.append({
#             'text': text,
#             'author': author,
#             'tags': tags
#         })
#
#     # Try to find and click the "Next" button
#     try:
#         next_button = driver.find_element(By.XPATH, '//li[@class="next"]/a')
#         next_button.click()
#         time.sleep(2)
#     except:
#         print("No more pages left.")
#         break
#
# driver.quit()
#
# # Print all collected quotes
# for i, quote in enumerate(all_quotes, start=1):
#     print(f"{i}. \"{quote['text']}\" - {quote['author']} | Tags: {', '.join(quote['tags'])}")



driver = webdriver.Firefox()
driver.get("https://quotes.toscrape.com")
driver.maximize_window()
time.sleep(1)

all_quotes = []

while True:
    quotes = driver.find_elements(By.CLASS_NAME, "quote")

    for quote in quotes:
        text = driver.find_element(By.CLASS_NAME, "text").text
        author = driver.find_element(By.CLASS_NAME, "author").text
        tags_elements = driver.find_elements(By.CLASS_NAME, "tag")
        tags = [tag.text for tag in tags_elements]


        all_quotes.append({
            'text' : text,
            'author' : author,
            'tags' : tags
        })

    try:
        next_button = driver.find_element(By.XPATH, '//li[@class="next"]/a')
        next_button.click()
        time.sleep(2)


    except:
        print("no more pages left")
        break
driver.quit()

for i, quote in enumerate(all_quotes, start=1):
    print(f"{i}. \"{quote['text']}\" - {quote['author']} | Tags: {', '.join(quote['tags'])}")
