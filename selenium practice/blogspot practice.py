import time
from array import typecodes
from itertools import count
from os import PRIO_PROCESS
from time import process_time

import requests
from openpyxl.reader.strings import read_string_table
from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.devtools.v136.io import close
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.ui import WebDriverWait


driver = webdriver.Firefox()
driver.get("https://testautomationpractice.blogspot.com/#")
driver.implicitly_wait(5)
# name = driver.find_element(By.ID, "name").send_keys("srini")
# email = driver.find_element(By.ID, "email").send_keys("imsri@amazon.com")
# phone = driver.find_element(By.ID, "phone").send_keys("6382568962")
# address = driver.find_element(By.ID, "textarea").send_keys("13-1-19, Pandiyan Valavu, Jalakandapuram")
# gender = driver.find_element(By.ID, "male").click()
#
# days = driver.find_elements(By.XPATH, "//input[@type='checkbox' and contains(@id,'day')]")
# print(len(days))
#
# for i in days:
#     day = i.get_attribute('id')
#     if day == "friday":
#         i.click()
#         print("selected days is: ",day)
#
# country = Select(driver.find_element(By.ID,'country'))
# country.select_by_value("india")
# time.sleep(2)
# country.select_by_index(3)
# time.sleep(2)
# country.select_by_visible_text("Australia")
#
# colors = Select(driver.find_element(By.XPATH, "//select[@id='colors']"))
# # colors.select_by_value("Red")
# time.sleep(2)
# colors.select_by_index(4)
#
# animals = Select(driver.find_element(By.XPATH, "//select[@id='animals']"))
# animals.select_by_index(4)
#? ==================================================================
## DATE_PICKER--------------1
#
# driver.find_element(By.ID, "datepicker").click()
#
# exp_year = "2024"
# exp_month = "April"
# exp_day = "22"
#
# while True:
#     year = driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']").text
#     month = driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
#
#     if year == exp_year and month == exp_month:
#         break
#
#     else:
#         driver.find_element(By.XPATH, "//span[@class='ui-icon ui-icon-circle-triangle-w']").click()
#
# day = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']//a")
#
# for i in day:
#     if i.text == exp_day:
#         i.click()

## =======================================================================================================
#DATE PICKER-----------2

# driver.find_element(By.ID, "txtDate").click()
#
# year_2 = Select(driver.find_element(By.XPATH, "//select[@class='ui-datepicker-year']"))
# year_2.select_by_visible_text("2023")
# month_2 = Select(driver.find_element(By.XPATH, "//select[@class='ui-datepicker-month']"))
# month_2.select_by_value("3")
#
# days_2 = driver.find_elements(By.XPATH, "//table[@class='ui-datepicker-calendar']//a")
#
# for i in days_2:
#     if i.text == "22":
#         i.click()
#         break

##===============================================================================================================

##ALERTS

# simple_alert = driver.find_element(By.ID, "alertBtn").click()
# time.sleep(2)
# driver.switch_to.alert.accept()
# confirm_alert = driver.find_element(By.ID, "confirmBtn").click()
# time.sleep(2)
# driver.switch_to.alert.dismiss()
# text = driver.find_element(By.ID, "demo").text
# print(text)
# prompt_alert = driver.find_element(By.ID, "promptBtn").click()
# time.sleep(2)
# driver.switch_to.alert.send_keys("srini")
# driver.switch_to.alert.accept()
# text = driver.find_element(By.ID, "demo").text
# print(text)

# =======================================================================================================
# UPLOAD FILES

# ONE FILE
# file = driver.find_element(By.XPATH, "//input[@id='singleFileInput']")
# file.send_keys("/home/ANT.AMAZON.COM/imsri/sss.py")
#
# # MULTIPLE FILES
# files = driver.find_element(By.XPATH, "//input[@id='multipleFilesInput']")
# files.send_keys("/home/ANT.AMAZON.COM/imsri/sss.py\n/home/ANT.AMAZON.COM/imsri/Pictures/Screenshots/ss.png")
# # ===================================================================================================================

# STATIC TABLE

# table = driver.find_element(By.NAME, "BookTable")
# rows = driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr")
# column = driver.find_elements(By.XPATH, "//table[@name='BookTable']//th")
# # print(len(rows))
# # print(len(column))

# def avg_price_book():
#     price = driver.find_elements(By.XPATH, "//table[@name='BookTable']//tr//td[4]")
#     avg = []
#     for i in price:
#         book = i.text
#         avg.append(int(book))
#
#     return  sum(avg)/len(avg)
# print(avg_price_book())

# =============================================================================================================
# DYNAMIC TABLE

# def dynamic_table():
#     dynamic_table = driver.find_elements(By.XPATH, "//table[@id='taskTable']//td[5]")
#     avg = []
#     for i in dynamic_table:
#         value = i.text.strip()           # e.g. "0.83 Mb/s"
#         # keep only digits and decimal point
#         number = ''.join(ch for ch in value if ch.isdigit() or ch == '.')
#         if number:                       # skip empty cells
#             avg.append(float(number))
#     return sum(avg) / len(avg) if avg else 0
#
# print(dynamic_table())

# ========================================================================================================
# PAGINATION WEB TABLE

# checkboxes = driver.find_elements(By.XPATH, "//tbody/tr//td[4]//input")
#
# for c in checkboxes:
#     c.click()
# time.sleep(2)
#
# driver.find_element(By.XPATH, "//a[normalize-space()='2']").click()
# time.sleep(2)
# checkboxes = driver.find_elements(By.XPATH, "//tbody/tr//td[4]//input")
#
# for c in checkboxes:
#     c.click()
# time.sleep(2)
# driver.find_element(By.XPATH, "//a[normalize-space()='3']").click()
# time.sleep(2)
# checkboxes = driver.find_elements(By.XPATH, "//tbody/tr//td[4]//input")
#
# for c in checkboxes:
#     c.click()
# time.sleep(2)
#
# driver.find_element(By.XPATH, "//a[normalize-space()='4']").click()
# time.sleep(2)
# checkboxes = driver.find_elements(By.XPATH, "//tbody/tr//td[4]//input")
#
# for c in checkboxes:
#     c.click()

# ===========================================================================================

# TABS

# driver.find_element(By.XPATH, "//input[@id='Wikipedia1_wikipedia-search-input']").send_keys("selenium")
# driver.find_element(By.CLASS_NAME,"wikipedia-search-button").click()
# search_results = driver.find_elements(By.XPATH, "//div[@id='Wikipedia1_wikipedia-search-results']//a")
# for s in search_results:
#     title = s.text
#     print(title)
#     s.click()
# print(len(search_results))
#
# win = driver.window_handles
#
# for w in win[1:]:
#     driver.switch_to.window(w)
#     print(driver.title)
#     driver.close()
#     time.sleep(1)
# ======================================================================================================
# DYNAMIC BUTTON
# driver.switch_to.window(driver.window_handles[0])

# driver.switch_to.window(win[0])
# driver.find_element(By.XPATH, "//button[@class='start' or contains(@name,'st')]").click()
# time.sleep(2)
# driver.find_element(By.XPATH, "//button[@class='start' or contains(@name,'st')]").click()

# ==========================================================================================================

# ALERTS & POPUPS

# alert = driver.find_element(By.ID, "alertBtn").click()
# time.sleep(1)
# driver.switch_to.alert.accept()
#
# confirm_alert = driver.find_element(By.ID, "confirmBtn").click()
# time.sleep(1)
# driver.switch_to.alert.accept()
# msg = driver.find_element(By.XPATH, "//p[@id='demo']")
# print(msg.text)
#
# prompt_alert = driver.find_element(By.ID, "promptBtn").click()
# time.sleep(1)
# input = driver.switch_to.alert.send_keys("Hiii srini...")
# driver.switch_to.alert.accept()
# msg = driver.find_element(By.XPATH, "//p[@id='demo']")
# print(msg.text)

# ===========================================================================================

# NEW TAB
# tab = driver.find_element(By.XPATH, "//button[@onclick='myFunction()']")
# driver.execute_script("arguments[0].scrollIntoView();",tab)
# time.sleep(1)
# tab.click()
# time.sleep(1)
# window = driver.window_handles
# driver.switch_to.window(window[1])
# time.sleep(1)
# print(driver.title)
# driver.close()
# driver.switch_to.window(window[0])

# =============================================================================================
# POP UP WINDOWS

# driver.find_element(By.ID, "PopUp").click()
# print(driver.title)
# ==========================================================================================

# MOUSE HOVER

# point = driver.find_element(By.XPATH, "//button[@class='dropbtn']")
# driver.execute_script("arguments[0].scrollIntoView();",point)
# laptops = driver.find_element(By.XPATH, "//a[normalize-space()='Laptops']")
act = ActionChains(driver)
# act.move_to_element(point).move_to_element(laptops).click().perform()

# ============================================================================================

# # DOUBLE CLICK
# double_click = driver.find_element(By.XPATH, "//button[@ondblclick='myFunction1()']")
# driver.execute_script("arguments[0].scrollIntoView();",double_click)
# act.double_click(double_click).perform()

# ============================================================================================

# DRAG & DROP

# element = driver.find_element(By.XPATH,"//div[@id='draggable']")
# try:
#     driver.execute_script("arguments[0].scrollIntoView();", element)
#     target = driver.find_element(By.XPATH, "//div[@id='droppable']")
#     act.drag_and_drop(element, target).perform()
#     print("successfully dragged")
# except:
#     print("can't find element")

# =================================================================================================

# # SLIDER
#
# start = driver.find_element(By.XPATH, "/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[3]/div/aside/div/div[9]/div[1]/div/span[1]")
# driver.execute_script("arguments[0].scrollIntoView();",start)
# end = driver.find_element(By.XPATH, "/html/body/div[4]/div[2]/div[2]/div[2]/div[2]/div[2]/div[2]/div/div[4]/div[3]/div/aside/div/div[9]/div[1]/div/span[2]")
#
# print("BEFORE SLIDING............................")
# print(start.location)
# print(end.location)
#
# act.drag_and_drop_by_offset(start,xoffset=40,yoffset=0).perform()
# act.drag_and_drop_by_offset(end,xoffset=-50,yoffset=0).perform()
#
# print("AFTER SLIDING............................")
# print(start.location)
# print(end.location)

# ====================================================================================================
# SCROLLING DROP DOWN

# scrolling_drop_down = driver.find_element(By.XPATH, "//input[@id='comboBox']")
# driver.execute_script("arguments[0].scrollIntoView();",scrolling_drop_down)
# scrolling_drop_down.click()
# items = driver.find_elements(By.XPATH, "//div[@id='dropdown']//div")
# # print(len(items))
#
# for item in items:
#     if item.text == "Item 10":
#         item.click()
#         break
#     else:
#         print("ddddddddddddd")

# ==========================================================================================================
#
# # LABLES
Label = driver.find_element(By.XPATH, "//div[@id='mobiles']//label")
driver.execute_script("arguments[0].scrollIntoView();",Label)

# Labels= driver.find_elements(By.XPATH, "//div[@id='mobiles']//label")
# for l in Labels:
#     print(l.text)

# ==============================================================================================================

# LAPTOP LINKS

# lap_links = driver.find_elements(By.XPATH, "//*[@id='laptops']//a")
# for lap in lap_links:
#     print(lap.get_attribute('href'))
#     act.key_down(Keys.CONTROL).click(lap).perform()
#
# window = driver.window_handles
# for win_links  in window[1:]:
#     driver.switch_to.window(win_links)
#     print(driver.title)
#     driver.close()
#     time.sleep(1)

# ============================================================================================================

#BROKEN LINKS

# broken_links = driver.find_elements(By.XPATH, "//div[@id='broken-links']//a")
# print(len(broken_links))
#
# count = 0
#
# for b in broken_links:
#     url = b.get_attribute("href")
#
#     try:
#         res = requests.head(url)
#     except:
#         None
#
#     if res.status_code >= 400:
#         print(url, "is broken link")
#         count += 1
#     else:
#         print(url, "valid link")
# print("number of broken links :", count)

##========================================================================================================

#VISITORS

# wait = WebDriverWait(driver,15)
# visitor_element = wait.until(
#     EC.presence_of_element_located((By.ID,"Stats1_totalCount"))
#     )
#
# wait.until(lambda d: visitor_element.text.strip() != "")
#
# visitor_text = visitor_element.text.strip()
# print("Visitor text:", visitor_text)
#
# visitor_number = int(visitor_text.replace(",",""))
# print("Visitor number:", visitor_number)

# ==============================================================================================================

#FORM
# driver.find_element(By.ID, "input1").send_keys("ssssssssssssssssssssssssssssssss ssssssssssssssssssssssss dddddddddddddddddddddddddddddd")
# driver.find_element(By.XPATH, "//button[@id='btn1']").click()
# driver.find_element(By.ID, "input2").send_keys("skdjbgksj kjefkajefkaj kjafkjabkfja kjaefkjb")
# driver.find_element(By.XPATH, "//button[@id='btn2']").click()
# driver.find_element(By.ID, "input3").send_keys("kdjfbkaej qjwfjqwfkj kjwfjwdKJN KJWDJhldnk NHAKJSFN")
# driver.find_element(By.XPATH, "//button[@id='btn3']").click()

##=====================================================================================================================

#FOOTER LINKS
# home = driver.find_element(By.XPATH, "//div[@id='PageList1']//a[normalize-space()='Home']")
# driver.execute_script("arguments[0].scrollIntoView();",home)
# home.click()
# driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
#
# hidden_elements = driver.find_element(By.XPATH, "//a[normalize-space()='Hidden Elements & AJAX']").click()
# toggle_input2 = driver.find_element(By.XPATH, "//button[@id='toggleInput']").click()
# toggle_checkbox2 = driver.find_element(By.XPATH, "//button[@id='toggleCheckbox']").click()
# toggle_ajax = driver.find_element(By.XPATH, "//button[@id='loadContent']").click()
#
# inputbox1 = driver.find_element(By.XPATH, "//div[@id='container']//input[@id='input1']").send_keys("HIIIIII")
# inputbox2 = driver.find_element(By.XPATH,"//div[@id='container']//input[@id='input2']").send_keys("HOWW RRRRRRRR UUUUUU???")
#
# checkbox1 = driver.find_element(By.XPATH, "//input[@id='checkbox1']").click()
# checkbox2 = driver.find_element(By.XPATH, "//input[@id='checkbox2']").click()
#
# print(driver.find_element(By.XPATH, "//h2[normalize-space()='AJAX Content Loaded']").text)


##================================================================================================



driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")

frames = driver.find_element(By.XPATH,"//td[@class='columns-cell']")
driver.switch_to.frame(frames)
driver.find_element(By.XPATH, "/input[1]").send_keys("ssssssssss")



































































