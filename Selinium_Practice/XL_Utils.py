import openpyxl

from openpyxl.styles import PatternFill

def getRowCount(file,SheetName):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[SheetName]
    return (sheet.max_row)

def getcolumnCount(file,SheetName):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[SheetName]
    return (sheet.max_column)

def readdata(file,SheetName,rowNum,columnNum):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[SheetName]
    return (sheet.cell(rowNum,columnNum).value)

def writedata(file,SheetName,rownum,columnNum,data):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[SheetName]
    sheet.cell(rownum,columnNum).value=data
    workbook.save(file)

def greencolor(file,SheetName,rownum,columnNum):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[SheetName]
    greenfill = PatternFill(start_color='60b212',end_color='60b212', fill_type='solid')
    sheet.cell(rownum,columnNum).fill=greenfill
    workbook.save(file)

def redcolor(file,sheetName,rowNum,columnNum):
    workbook = openpyxl.load_workbook(file)
    sheet = workbook[sheetName]
    redfill = PatternFill(start_color='ff0000',end_color='ff0000',fill_type='solid')
    sheet.cell(rowNum,columnNum).fill=redfill
    workbook.save(file)
