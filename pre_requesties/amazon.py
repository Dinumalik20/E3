# from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# total_iamge=driver.find_elements("tag name","img")
# count=0
# for i in total_iamge:
#     count+=1
# print(count)
from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
sleep(3)
total_row=driver.find_elements("css selector","[name='BookTable'] tr")
print("total row",len(total_row))
total_column=driver.find_elements("css selector","[name='BookTable'] th")
print("total column",len(total_column))
total_data=driver.find_elements("css selector","[name='BookTable'] td")
print("total data",len(total_data))
driver.quit()













# total_colomn=driver.find_elements("css selector","#emptable th")
# print("total column",len(total_colomn))
# total_row=driver.find_elements("css selector","#emptable tr")
# print("total row",len(total_row))
# total_data=driver.find_elements("css selector","#emptable td")
# print("total data",len(total_data))
















# eg1
# driver.get("https://demowebshop.tricentis.com/register")
# driver.maximize_window()
# sleep(3)
# driver.find_element("link text","Register").click()
# driver.quit()

# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# driver.find_element("id","twotabsearchtextbox").send_keys("iphone")
# sleep(3)
# driver.find_element("id","nav-search-submit-button").click()
# sleep(3)
# iphone_16="iPhone 16 128 GB: 5G Mobile Phone with Camera Control, A18 Chip and a Big Boost in Battery Life. Works with AirPods; Black"
# driver.find_element("link text",iphone_16).click()
# sleep(2)
# driver.quit()

# eg3:(other than anchor and span)
# was to click mobile in flipkart.com

# driver.get("https://www.flipkart.com/")
# driver.maximize_window()
# sleep(3)
# driver.find_element("link text", "✕").click()
# sleep(2)
# driver.find_element("link text","Mobiles").click()
# sleep(3)
# driver.quit()


# eg4:(other than anchor or span)

# driver.get("https://www.irctc.co.in/nget/train-search")
# driver.maximize_window()
# sleep(3)
# driver.find_element("link text","English").click()