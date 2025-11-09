import openpyxl

# WRITING SAME DATS ON FILE

# file = "/home/ANT.AMAZON.COM/imsri/dummy.xlsx"
# workbook = openpyxl.load_workbook(file)
# sheet = workbook["Sheet1"]
#
# for r in range(1,6):
#     for c in range(1,4):
#         sheet.cell(r,c).value="sriniiiiii"
#
# workbook.save(file)


# WRITING DIFFERENT DATAS ON FILE


file = "/home/ANT.AMAZON.COM/imsri/dummy.xlsx"
workbook = openpyxl.load_workbook(file)
sheet = workbook["Sheet2"]

sheet.cell(1,1).value = 1
sheet.cell(1,2).value = "srini"
sheet.cell(1,3).value = "jkpm"


sheet.cell(2,1).value = 2
sheet.cell(2,2).value = "vijay"
sheet.cell(2,3).value = "leo"


workbook.save(file)