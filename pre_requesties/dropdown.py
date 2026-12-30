# from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep


# from selenium.webdriver.support.select import Select

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# from selenium.webdriver.support.select import Select
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/desktops")
# driver.maximize_window()
# sleep(3)
# country_dropdown=driver.find_element("id","country")
# ssd=Select(country_dropdown)
#
# ssd.select_by_index(3)
# ssd.select_by_value("india")
# ssd.select_by_visible_text("India")
# sort_by=driver.find_element("id","products-orderby")
# view_as=driver.find_element("id","products-viewmode")
# add_cart=driver.find_element("xpath","//input[@class='button-2 product-box-add-to-cart-button']")
#
# ssd1=Select(sort_by)
# ssd1.select_by_visible_text("Price: Low to High")
#
# dispaly=driver.find_element("id","products-pagesize")
# dispaly=Select(dispaly)
# dispaly.select_by_index(8)
#
# ssd3=Select(view_as)
# ssd3.select_by_visible_text("List")
#
# sleep(3)
# add_cart.click()
#

#multiselect dropdown
#was to select more than one options in colors dropdown
# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# colors=driver.find_element("id","colors")
# #selection process
# msd=Select(colors)
# #index
# msd.select_by_index(0)
# #value
# msd.select_by_value("blue")
# #visible_text
# msd.select_by_visible_text("Yellow")
# sleep(3)
# #desection process:
# #deselected by using index
# msd.deselect_by_index(0)
# #deselected by value
# msd.select_by_value("blue")
# #deselected by text
# msd.deselect_by_visible_text("Yellow")
#
# #deselected by all
# msd.deselect_all()
# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.passportindia.gov.in/psp/Grievances")
# driver.maximize_window()
# sleep(3)
# pass_number=driver.find_element("xpath","//select[@class='rgt-row1 form-select']")
# ssd=Select(pass_number)
# sleep(2)
# ssd.select_by_index(3)
# post_office=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[2]")
# ssd1=Select(post_office)
# sleep(2)
# ssd1.select_by_value("193")
# category=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[3]")
# ssd2=Select(category)
# ssd2.select_by_visible_text("Passport Booklet related issues")
# sleep(2)
# sub_category=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[4]")
# ssd3=Select(sub_category)
# ssd3.select_by_index(1)
# sleep(3)
# driver.quit()

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)                                                                                                                00/0
# driver=Chrome(opts)
# driver.get("https://www.passportindia.gov.in/psp")
# driver.maximize_window()
# sleep(3)
# driver.find_element("css selector",".btn-close").click()
# sleep(2)
# driver.find_element("xpath"," //p[text()='Register Feedback / Grievance']").click()
# sleep(2)
# states_dd=driver.find_element("xpath"," //label[text()='Passport Seva Kendra / Post Office PSKs']/following-sibling::select")
# ssd=Select(states_dd)
# data=ssd.options
# out={}
# for i in range(1,len(data)):
#     if data[i].text[0] not in out:
#         out[data[i].text[0]]=1
#     else:
#         out[data[i].text[0]]+=1
# print(out)
# driver.quit()
# for i in range(1,len(data)):
#     if data[i].text[0] not in out:
#         out[data[i].text[0]]=[data[i].text]
#     else:
#         out[data[i].text[0]]+=[data[i].text]
# print(out)

# for i in range(1,len(data)):
#     count=0
#     for j in data[i].text[0]:
#         if j in "aeiouAEIOU":
#             count=+1
#         else:
#             out[data[i].text[0]]=count

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# animals=driver.find_element("id","animals")
# msd=Select(animals)
# msd.select_by_index(0)
# msd.select_by_index(2)
# msd.select_by_index(4)
# #extracting only selected options
# data=msd.all_selected_options
# for i in data:
#     print(i.text)
# driver.quit()

#extarcting from selected options
#first selected options

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# aniaml=driver.find_element("id","animals")
# msd=Select(aniaml)
# data=msd.first_selected_option
# print(data.text)
# driver.quit()

from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.myntra.com/")
# driver.maximize_window()
# sleep(3)
# search=driver.find_element("xpath","//input[contains(@placeholder,'Search')]")
# search.send_keys("shirts")
# sleep(2)
# options=driver.find_elements("xpath","//li[@class='desktop-suggestion null']")
# selected_options="Shirts Men Casual"
# for i in options:
#     if i.text== selected_options:
#         i.click()
#         break
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# search=driver.find_element("xpath","//input[@id='twotabsearchtextbox']")
# search.send_keys("shirts")
# sleep(3)
# options=driver.find_elements("xpath","//div[@class='s-suggestion s-suggestion-ellipsis-direction']")
# selected_options="shirts"

#
#
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome
# driver.get("")

# opts= ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(2)
# search=driver.find_element("id","twotabsearchtextbox")
# search.send_keys("shirts")
# sleep(3)
# options=driver.find_elements("xpath","//div[@class='s-suggestion s-suggestion-ellipsis-direction']")
# selected_options=
# for i in options:
#     if i.text in selected_options:
#         i.click()
#         break
# sleep(2)
# driver.quit()
# o














from selenium.webdriver import Chrome,ChromeOptions
opts=ChromeOptions()
opts





















# from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep


# from selenium.webdriver.support.select import Select

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# from selenium.webdriver.support.select import Select
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/desktops")
# driver.maximize_window()
# sleep(3)
# country_dropdown=driver.find_element("id","country")
# ssd=Select(country_dropdown)
#
# ssd.select_by_index(3)
# ssd.select_by_value("india")
# ssd.select_by_visible_text("India")
# sort_by=driver.find_element("id","products-orderby")
# view_as=driver.find_element("id","products-viewmode")
# add_cart=driver.find_element("xpath","//input[@class='button-2 product-box-add-to-cart-button']")
#
# ssd1=Select(sort_by)
# ssd1.select_by_visible_text("Price: Low to High")
#
# dispaly=driver.find_element("id","products-pagesize")
# dispaly=Select(dispaly)
# dispaly.select_by_index(8)
#
# ssd3=Select(view_as)
# ssd3.select_by_visible_text("List")
#
# sleep(3)
# add_cart.click()
#

#multiselect dropdown
#was to select more than one options in colors dropdown
# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# colors=driver.find_element("id","colors")
# #selection process
# msd=Select(colors)
# #index
# msd.select_by_index(0)
# #value
# msd.select_by_value("blue")
# #visible_text
# msd.select_by_visible_text("Yellow")
# sleep(3)
# #desection process:
# #deselected by using index
# msd.deselect_by_index(0)
# #deselected by value
# msd.select_by_value("blue")
# #deselected by text
# msd.deselect_by_visible_text("Yellow")
#
# #deselected by all
# msd.deselect_all()
# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.passportindia.gov.in/psp/Grievances")
# driver.maximize_window()
# sleep(3)
# pass_number=driver.find_element("xpath","//select[@class='rgt-row1 form-select']")
# ssd=Select(pass_number)
# sleep(2)
# ssd.select_by_index(3)
# post_office=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[2]")
# ssd1=Select(post_office)
# sleep(2)
# ssd1.select_by_value("193")
# category=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[3]")
# ssd2=Select(category)
# ssd2.select_by_visible_text("Passport Booklet related issues")
# sleep(2)
# sub_category=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[4]")
# ssd3=Select(sub_category)
# ssd3.select_by_index(1)
# sleep(3)
# driver.quit()

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.passportindia.gov.in/psp")
# driver.maximize_window()
# sleep(3)
# driver.find_element("css selector",".btn-close").click()
# sleep(2)
# driver.find_element("xpath"," //p[text()='Register Feedback / Grievance']").click()
# sleep(2)
# states_dd=driver.find_element("xpath"," //label[text()='Passport Seva Kendra / Post Office PSKs']/following-sibling::select")
# ssd=Select(states_dd)
# data=ssd.options
# out={}
# for i in range(1,len(data)):
#     if data[i].text[0] not in out:
#         out[data[i].text[0]]=1
#     else:
#         out[data[i].text[0]]+=1
# print(out)
# driver.quit()
# for i in range(1,len(data)):
#     if data[i].text[0] not in out:
#         out[data[i].text[0]]=[data[i].text]
#     else:
#         out[data[i].text[0]]+=[data[i].text]
# print(out)

# for i in range(1,len(data)):
#     count=0
#     for j in data[i].text[0]:
#         if j in "aeiouAEIOU":
#             count=+1
#         else:
#             out[data[i].text[0]]=count

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# animals=driver.find_element("id","animals")
# msd=Select(animals)
# msd.select_by_index(0)
# msd.select_by_index(2)
# msd.select_by_index(4)
# #extracting only selected options
# data=msd.all_selected_options
# for i in data:
#     print(i.text)
# driver.quit()

#extarcting from selected options
#first selected options

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# aniaml=driver.find_element("id","animals")
# msd=Select(aniaml)
# data=msd.first_selected_option
# print(data.text)
# driver.quit()

from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.myntra.com/")
# driver.maximize_window()
# sleep(3)
# search=driver.find_element("xpath","//input[contains(@placeholder,'Search')]")
# search.send_keys("shirts")
# sleep(2)
# options=driver.find_elements("xpath","//li[@class='desktop-suggestion null']")
# selected_options="Shirts Men Casual"
# for i in options:
#     if i.text== selected_options:
#         i.click()
#         break
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# search=driver.find_element("xpath","//input[@id='twotabsearchtextbox']")
# search.send_keys("shirts")
# sleep(3)
# options=driver.findnc_elements("xpath","//div[@class='s-suggestion s-suggestion-ellipsis-direction']")
# selected_options="shirts"

#
#
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome
# driver.get("")

# opts= ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(2)
# search=driver.find_element("id","twotabsearchtextbox")
# search.send_keys("shirts")
# sleep(3)
# options=driver.find_elements("xpath","//div[@class='s-suggestion s-suggestion-ellipsis-direction']")
# selected_options=
# for i in options:
#     if i.text in selected_options:
#         i.click()
#         break
# sleep(2)
# driver.quit()
# o














from selenium.webdriver import Chrome,ChromeOptions
opts=ChromeOptions()
opts





















# from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep


# from selenium.webdriver.support.select import Select

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# from selenium.webdriver.support.select import Select
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/desktops")
# driver.maximize_window()
# sleep(3)
# country_dropdown=driver.find_element("id","country")
# ssd=Select(country_dropdown)
#
# ssd.select_by_index(3)
# ssd.select_by_value("india")
# ssd.select_by_visible_text("India")
# sort_by=driver.find_element("id","products-orderby")
# view_as=driver.find_element("id","products-viewmode")
# add_cart=driver.find_element("xpath","//input[@class='button-2 product-box-add-to-cart-button']")
#
# ssd1=Select(sort_by)
# ssd1.select_by_visible_text("Price: Low to High")
#
# dispaly=driver.find_element("id","products-pagesize")
# dispaly=Select(dispaly)
# dispaly.select_by_index(8)
#
# ssd3=Select(view_as)
# ssd3.select_by_visible_text("List")
#
# sleep(3)
# add_cart.click()
#

#multiselect dropdown
#was to select more than one options in colors dropdown
# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# colors=driver.find_element("id","colors")
# #selection process
# msd=Select(colors)
# #index
# msd.select_by_index(0)
# #value
# msd.select_by_value("blue")
# #visible_text
# msd.select_by_visible_text("Yellow")
# sleep(3)
# #desection process:
# #deselected by using index
# msd.deselect_by_index(0)
# #deselected by value
# msd.select_by_value("blue")
# #deselected by text
# msd.deselect_by_visible_text("Yellow")
#
# #deselected by all
# msd.deselect_all()
# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.passportindia.gov.in/psp/Grievances")
# driver.maximize_window()
# sleep(3)
# pass_number=driver.find_element("xpath","//select[@class='rgt-row1 form-select']")
# ssd=Select(pass_number)
# sleep(2)
# ssd.select_by_index(3)
# post_office=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[2]")
# ssd1=Select(post_office)
# sleep(2)
# ssd1.select_by_value("193")
# category=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[3]")
# ssd2=Select(category)
# ssd2.select_by_visible_text("Passport Booklet related issues")
# sleep(2)
# sub_category=driver.find_element("xpath","(//select[@class='rgt-row1 form-select'])[4]")
# ssd3=Select(sub_category)
# ssd3.select_by_index(1)
# sleep(3)
# driver.quit()

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.passportindia.gov.in/psp")
# driver.maximize_window()
# sleep(3)
# driver.find_element("css selector",".btn-close").click()
# sleep(2)
# driver.find_element("xpath"," //p[text()='Register Feedback / Grievance']").click()
# sleep(2)
# states_dd=driver.find_element("xpath"," //label[text()='Passport Seva Kendra / Post Office PSKs']/following-sibling::select")
# ssd=Select(states_dd)
# data=ssd.options
# out={}
# for i in range(1,len(data)):
#     if data[i].text[0] not in out:
#         out[data[i].text[0]]=1
#     else:
#         out[data[i].text[0]]+=1
# print(out)
# driver.quit()
# for i in range(1,len(data)):
#     if data[i].text[0] not in out:
#         out[data[i].text[0]]=[data[i].text]
#     else:
#         out[data[i].text[0]]+=[data[i].text]
# print(out)

# for i in range(1,len(data)):
#     count=0
#     for j in data[i].text[0]:
#         if j in "aeiouAEIOU":
#             count=+1
#         else:
#             out[data[i].text[0]]=count

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# animals=driver.find_element("id","animals")
# msd=Select(animals)
# msd.select_by_index(0)
# msd.select_by_index(2)
# msd.select_by_index(4)
# #extracting only selected options
# data=msd.all_selected_options
# for i in data:
#     print(i.text)
# driver.quit()

#extarcting from selected options
#first selected options

# from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# aniaml=driver.find_element("id","animals")
# msd=Select(aniaml)
# data=msd.first_selected_option
# print(data.text)
# driver.quit()

from selenium.webdriver.support.select import Select
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.myntra.com/")
# driver.maximize_window()
# sleep(3)
# search=driver.find_element("xpath","//input[contains(@placeholder,'Search')]")
# search.send_keys("shirts")
# sleep(2)
# options=driver.find_elements("xpath","//li[@class='desktop-suggestion null']")
# selected_options="Shirts Men Casual"
# for i in options:
#     if i.text== selected_options:
#         i.click()
#         break
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# search=driver.find_element("xpath","//input[@id='twotabsearchtextbox']")
# search.send_keys("shirts")
# sleep(3)
# options=driver.find_elements("xpath","//div[@class='s-suggestion s-suggestion-ellipsis-direction']")
# selected_options="shirts"

#
#
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome
# driver.get("")

# opts= ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(2)
# search=driver.find_element("id","twotabsearchtextbox")
# search.send_keys("shirts")
# sleep(3)
# options=driver.find_elements("xpath","//div[@class='s-suggestion s-suggestion-ellipsis-direction']")
# selected_options=
# for i in options:
#     if i.text in selected_options:
#         i.click()
#         break
# sleep(2)
# driver.quit()


from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
# male_radio=driver.find_element("css selector","#male")
# male_radio.click()
#  if male_radio.is_selected():
#     print("its click")
# else:
#     print("its not selected")
# driver.quit()
check_boxex=driver.find_elements("xpath","//label[@for='days']/..//input")
print(len(check_boxex))

total=0
for i in check_boxex:
    total+=1
print(total)



