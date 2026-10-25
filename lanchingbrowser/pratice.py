
from time import sleep, time

# from selenium.webdriver import Chrome,  ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# chrome=Chrome(opts)
# from time import sleep
# from selenium.webdriver import Chrome
# chrome=Chrome()
# sleep(3)
# chrome.close()
# chrome=Chrome()
# sleep(5)
# chrome.close()
# from  time import sleep
# from  selenium.webdriver import Chrome,ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# chrome= Chrome(opts)
# sleep(3)
# chrome.get("https://www.facebook.com/")
# sleep(2)
# chrome.get("https://www.instagram.com/?hl=en")
# sleep(3)
# chrome.get("https://www.myntra.com/")
# sleep(4)
# chrome.close()


# from selenium.webdriver import Chrome, ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# chrome=Chrome(opts)
# print("1.facebook,2.amazon,3.flipkart")
# choice=input("enter number ")
# if choice=="1":
#      chrome.get(" https://www.facebook.com/")
# elif choice=="2":
#     chrome.get("https://www.amazon.in/")
# elif choice=="3":
#     chrome.get("https://www.flipkart.com/")
# else:
#     print("enter valid url")


# from time import sleep
# from selenium.webdriver import Chrome,ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# browser.get("https://www.nykaa.com/")
# browser.maximize_window()
# sleep(3)
# browser.minimize_window()
# sleep(2)
# browser.maximize_window()
# sleep(3)
# browser.close()





# from time import sleep
# from selenium.webdriver import Chrome,ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# browser.get("https://tinder.com/")
# browser.get("https://www.facebook.com/")
# sleep(2)
# browser.back()
# sleep(3)
# browser.forward()
# browser.close()


# from time import sleep
# # from selenium.webdriver import Chrome,ChromeOptions
# # opts=ChromeOptions()
# # opts.add_experimental_option("detach",True)
# # browser=Chrome(opts)
# # browser.maximize_window()
# # size1=browser.get_window_size()
# # print(size1)
# # size2=browser.get_window_size()
# # print(size2)

# from selenium.webdriver import Chrome,ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# positions=browser.get_window_position()
# print(positions)
# browser.maximize_window()
# print(positions)

#
# from selenium.webdriver import Chrome,ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# size_postison=browser.get_window_rect()
# print(size_postison)
# browser.maximize_window()
# print(size_postison)

# from selenium.webdriver import Chrome,ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# hieght=int(input("enter the hieght"))
# width=int(input("enter the width"))
# set_size=browser.set_window_size(hieght,width)
# print(set_size)

# from selenium.webdriver import Chrome,ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# x_axix=int(input("enter the x"))
# y_axix=int(input("enter the y"))
# set_position=browser.set_window_position(x_axix,y_axix)


# from selenium.webdriver import Chrome,ChromeOptions
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# x_axix=int(input("enter the x"))
# y_axix=int(input("enter the y"))
# hieght=int(input("enter the hieght"))
# width=int(input("enter the width"))
# browser=Chrome(opts)
# sleep(3)
# set_position_size=browser.set_window_position(x_axix,y_axix,hieght,width)







# from selenium.webdriver import Chrome, ChromeOptions
# from time import sleep
# opts= ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# browser.get("https://www.amazon.in/")
# browser.maximize_window()
# sleep(3)
# page_title=browser.title
# print(page_title)
# browser.close()
#
#
# from selenium.webdriver import Chrome, ChromeOptions
# from time import sleep
# opts= ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# browser.get("https://www.amazon.in/")
# browser.maximize_window()
# sleep(3)
# current_url=browser.current_url
# print(current_url)
# browser.close()
#
# from selenium.webdriver import Chrome, ChromeOptions
# from time import sleep
# opts= ChromeOptions()
# opts.add_experimental_option("detach",True)
# browser=Chrome(opts)
# browser.get("https://www.amazon.in/")
# browser.maximize_window()
# sleep(3)
# page_source=browser.page_source
# print(page_source)
# browser.close()

from selenium.webdriver import Chrome, ChromeOptions
from time import sleep
opts= ChromeOptions()
opts.add_experimental_option("detach",True)
input_url="https://www.myntra.com/"
expeted_tilte="Online Shopping for Women"

browser=Chrome(opts)
browser.get(input_url)
browser.get_window_size()
sleep(3)
if expeted_tilte in browser.title:
    print("test case pases")
else:
    print("test case failed")
browser.close()





from selenium.webdriver import Chrome, ChromeOptions
from time import sleep
opts= ChromeOptions()
opts.add_experimental_option("detach",True)
input_url="https://www.myntra.com/"
expeted_url="https://www.myntra.com/"

browser=Chrome(opts)
browser.get(input_url)
browser.maximize_window()
sleep(3)
current_url=browser.current_url
if expeted_url in current_url:
    print("test case passed")
else:
    print("test case failed")
browser.close()


from selenium.webdriver import Chrome, ChromeOptions
from time import sleep
opts= ChromeOptions()
opts.add_experimental_option("detach",True)
input_url="https://www.myntra.com/"
expeted_pagesource="Profile"

browser=Chrome(opts)
browser.get(input_url)
browser.maximize_window()
sleep(3)
current_pagesource=browser.page_source
if expeted_pagesource in current_pagesource:
    print("test case passed")
else:
    print("test case failed")
browser.close()

















