# from xlrd import *
# path="E:\E3\ExcelFiles\Data.xlsx"
# workbook=open_workbook(path)
# print(workbook)
# sheet=workbook.sheet_by_name("Sheet1")
# print(sheet)

# Read the data from the Excel :
"""
path = "../ExcelFiles/DataDrivenTesting.xlsx"

# To open an excel file we should follow the below code:

from xlrd import *

workbook = open_workbook(path)
# print(workbook)
# <xlrd.book.Book object at 0x000001E7BEA6B0E0>

# Specify the sheet name:
sheet = workbook.sheet_by_name("sample")
# print(sheet)
# <xlrd.sheet.Sheet object at 0x00000264864BC1A0>
'''
Syntax:
    sheet.row_values(row_number,column_start,column_end)
'''

"""
from trio._tests.type_tests import path

# wap to extract the first data from the excel sheet:
'''
from xlrd import *
path = "../ExcelFiles/DataDrivenTesting.xlsx"
workbook = open_workbook(path)
sheet = workbook.sheet_by_name("sample")
data = sheet.row_values(1)
print(data)
'''

# wapte the 3rd data's salary
'''
from xlrd import *
path = "../ExcelFiles/DataDrivenTesting.xlsx"
workbook = open_workbook(path)
sheet = workbook.sheet_by_name("sample")
salary = sheet.row_values(3,3,4)
# print(salary)
print("Salary:",int(salary[0]))
'''
# wapte all the employee names:
"""
# Extract the row count:
from xlrd import *
path = "../ExcelFiles/DataDrivenTesting.xlsx"
workbook = open_workbook(path)
sheet = workbook.sheet_by_name("sample")
# Count the no.of rows
row_count = sheet.nrows
column_count = sheet.ncols
# print("Total Rows:",row_count) # 9
# print("Total Column:",column_count)
for i in range(1,row_count):
    data = sheet.row_values(i,2,3)
    print(*data)
"""
# wap to extract the total salary of all employees
'''
from xlrd import *
path = "../ExcelFiles/DataDrivenTesting.xlsx"
workbook = open_workbook(path)
sheet = workbook.sheet_by_name("sample")
row_count = sheet.nrows
total_salary = 0
for i in range(1,row_count):
    data = sheet.row_values(i,3,4)
    total_salary=total_salary+int(*data)
print("Total Salary:",total_salary)
'''

# wap to extract the employees who is working in each department:
'''
from xlrd import *
path = "../ExcelFiles/DataDrivenTesting.xlsx"
workbook = open_workbook(path)
sheet = workbook.sheet_by_name("sample")
row_count = sheet.nrows
d = {}
for i in range(1,row_count):
    data = sheet.row_values(i)
    # print(data[2],"\t",int(data[-1])) # [1,empid,ename,salary,designation,deptno]
    if int(data[-1]) not in d:
        d[int(data[-1])] = [data[2]]
    else:
        d[int(data[-1])] += [data[2]]
print(d)'''

# from xlrd import *
# path="E:\E3\ExcelFiles\Demowebshop.xlsx"
# workbook=open_workbook(path)
# sheet=workbook.sheet_by_name("Sheet1")
# row_count=sheet.nrows
# credntials={}
# for i in range(1,row_count):
#     data=sheet.row_values(i)
#     # print(data)
#     credntials[(data[0],data[1])]=data[2]
# def screenshot(driver  ):
#     from datetime import datetime
#     path = "E:\E3\defect"
#     time_stamp = datetime.now().strftime("%d-%m-%y %H-%M-%S")
#     driver.save_screenshot(f'{path}/{time_stamp}.png')
#
#
# from selenium.webdriver import Chrome,ChromeOptions
# from selenium.webdriver.common.by import By
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# opts.add_argument("--incognito")
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# sleep(3)
# driver.find_element(By.CSS_SELECTOR,".ico-login").click()
# for cred,er in credntials:
#     email=driver.find_element(By.CSS_SELECTOR,"#Email")
#     email.clear()
#     email.send_keys(cred[0])
#     password=driver.find_element(By.CSS_SELECTOR,"#Password")
#     password.clear()
#     password.send_keys(cred[1])
#     login_btn=driver.find_element(By.CSS_SELECTOR,".button-1.login-button")
#     login_btn.click()
#     try:
#         assert driver.title==er
#         print("test case passed")
#     except:
#         print("test case failed")
#         screenshot(driver)
#     try:
#         assert driver.find_element(By.CSS_SELECTOR,".ico-logout").is_displayed()
#         driver.find_element(By.CSS_SELECTOR,".ico-logout").click()
#         sleep(2)
#         driver.find_element(By.CSS_SELECTOR, ".ico-login").click()
#     except:
#         pass
# sleep(3)
# driver.quit()


























