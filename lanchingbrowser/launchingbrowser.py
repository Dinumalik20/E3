# from selenium.webdriver.common.by import By
# import time
# from  selenium.webdriver import  Chrome
# chrome= Chrome()
# print("brwoser launch sucessfully")
# apprroach 1
from random import choice
from time import time

from selenium import webdriver
# from selenium.webdriver import  Chrome
# crome= Chrome()
# print("launch browser sucessfully")
# n=input()

# approach2
# from selenium.webdriver import Chrome
# from time import sleep
# crome=Chrome()
# print("browser launching sucessfully")
# sleep(3)

# approach3

from selenium.webdriver import Chrome, ChromeOptions
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
chrome=Chrome(opts)
print("launch browser sucessfully")

# from selenium.webdriver import Edge, EdgeOptions
# opts=EdgeOptions()
# opts.add_experimental_option("detach",True)
# edge=Edge(opts)
# print("launch browser sucessfully")

# from selenium.webdriver import Firefox
# fire=Firefox()
# print("launch sucessfully")
from selenium.webdriver import ChromeOptions,EdgeOptions
opts1=ChromeOptions()
opts1.add_experimental_option("detach",True)
opts2=EdgeOptions()
opts2.add_experimental_option("detach",True)

print("1.Chrome,2.Edge")
choice=input("enter browser")

if choice =="1":
    opts1=webdriver.Chrome(options=opts1)
elif choice =="2":
    opts2=webdriver.Edge(options=opts2)
else:
    print("enter vaild input")




















