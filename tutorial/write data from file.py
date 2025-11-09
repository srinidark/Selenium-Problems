from distutils.command.check import SilentReporter

import openpyxl
from distutils.command.check import 
# READ DATA FROM FILE

# file = "/home/ANT.AMAZON.COM/imsri/dummy.xlsx"
# workbook = openpyxl.load_workbook(file)
# sheet = workbook.active      #sheet = workbook["data"]      -----> get active sheet from exel
#
# for r in range(1,6):
#     for c in range(1,4):
#         sheet.cell(r,c).value="menaka"
#
# workbook.save(file)


# WRITE DATA FROM FILE

file = "/home/ANT.AMAZON.COM/imsri/dummy.xlsx1"
workbook = openpyxl.load_workbook(file)
sheet = workbook.active

sheet.cell(1,1).value=11111
sheet.cell(1,2).value="sri"

sheet.cell(2,1).value=22222
sheet.cell(2,2).value="loves"

sheet.cell(3,1).value=333333
sheet.cell(3,2).value="Menaka"

workbook.save(file)