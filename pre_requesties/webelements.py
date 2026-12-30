from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# no_ofcheckbox=driver.find_elements("xpath","//label[@for='days']/..//input")
# print(no_ofcheckbox)
# #approach1
# print("total check box",len(no_ofcheckbox))
# #approach2
# total=0
# for i in no_ofcheckbox:
#     total+=1
# print("total check box",total)
# sleep(3)
# driver.quit()
from idlelib import debugger_r

# 2.was to check only the even number check boxex
# from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# no_ofcheckbox=driver.find_elements("xpath","//label[@for='days']/..//input")
# for i in range(len(no_ofcheckbox)):
#     if i%2==1:
#         no_ofcheckbox[i].click()


#3.was to click on last 4 check boxes
# from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# checkboxes= driver.find_elements("xpath","//label[@for='days']/..//input")
# for i in checkboxes[:3]:
#     i.click()

# 4 toggle the boxes
# from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# checkboxes= driver.find_elements("xpath","//label[@for='days']/..//input")
# for i in checkboxes[:3]:
#     i.click()
# sleep(3)
#
# for i in checkboxes:
#     if i.is_selected():
#         i.click()
#     else:
#         i.click()
#was to click on specific check boxes
# day="thursday"
# day_xpath=f"//input[@id={day}]"
# driver.find_element("xpath",day_xpath).click()
# print(day,"selected sucsessfully")
# driver.quit()



from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# # driver.get("https://www.wikipedia.org/")
# driver.maximize_window()
# sleep(3)
# #incepting an elemenet
# english=driver.find_element("id","js-link-box-en")
# expted_tool_tip="English — Wikipedia — The Free Encyclopedia"
# actual_tool_tip=english.get_attribute("title")
# if expted_tool_tip==actual_tool_tip:
#     print("testcase passed")
#     english.click()
# else:
#     print("test case failed")
# sleep(2)
# driver.quit()

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# sleep(3)
# links=driver.find_elements("tag name","a")
# for i in links:
#      print(i.get_attribute("href"))
# driver.quit()


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# text=driver.find_elements("xpath","//h2[@class='a-size-medium a-spacing-none a-color-base a-text-normal']")
# for i in text:
#     print(i.get_attribute("aria-label"))
# driver.quit()

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.flipkart.com/")
# driver.maximize_window()
# sleep(3)
# mobile_names=driver.find_elements("xpath","//div[@class='lvJbLV col-12-12']/descendant::div[@class='RG5Slk']")
# total_mobile=0
# for i in len(total_mobile):
#     print(i.text)
#     total_mobile+=1
# sleep(2)
# driver.quit()
# total_price=driver.find_elements("xpath","//table[@name='BookTable']//td[4]")
# text_name=driver.find_elements("xpath","//table[@name='BookTable']//tbody//td[1]")
# total=0
# for i in text_name:
#      print(i.text)
# for j in total_price:
#     cost=j.text
#     total+=int(cost)
#     print("total price",total)
# sleep(2)
# driver.quit()
#
# for i in range(len(total_price,text_name)):
#     print(text_name[i],"\t",total_price[i])

opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://www.flipkart.com/")
driver.maximize_window()
sleep(3)
close=driver.find_element("xpath","//span[@role='button']")
close.click()
search=driver.find_element("name","q")
search.send_keys("mobiles")
search.submit()
mobile_name=driver.find_elements("xpath","//div[@class='RG5Slk']")
mobile_price=driver.find_elements("xpath","//div[@class='hZ3P6w DeU9vF']")
highest_mobile=''
highest_price=0
lowest_price=0
for mobiles,price in zip(mobile_name,mobile_price):
    name=mobiles.text
    price_text=price.text
    price_value=int(price_text.replace("₹", "").replace(",", "").strip())
    if price_value>highest_price:
        highest_price=price_value
        highest_mobile=name
print("highest mobile",highest_mobile)
print("high price",highest_price)
        # print(mobiles.text,"\t",price.text)

sleep(3)
driver.quit()

