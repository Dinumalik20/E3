from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
sleep(3)
xpath_register="html/body/div[4]/div[1]/div[1]/div[2]/div[1]/ul/li[1]/a"
driver.find_element("xpath",xpath_register).click()

# driver.get("file:///D:/E3/SeleniumPratice/lanchingbrowser/xpath.html")
# driver.maximize_window()
# sleep(3)
# driver.find_element("xpath","html/body/div[1]/input[1]").send_keys("username")
# sleep(2)
# driver.find_element("xpath","html/body/div[1]/input[2]").send_keys("username2")
# sleep(2)
# driver.find_element("xpath","html/body/div[2]/input[1]").send_keys("username3")
# sleep(2)
# driver.find_element("xpath","html/body/div[2]/input[2]").send_keys("username4")
#






# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# driver.find_element("css selector",".ico-login").click()
# sleep(2)
# driver.find_element("css selector","#Email").send_keys("dinumalik333@gmail.com")
# sleep(2)
# driver.find_element("css selector",".password").send_keys("dinu123")
# sleep(2)
# driver.find_element("css selector","[value='Log in']").click()

# driver.find_element("css selector",".ico-register").click()
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# checbox=driver.find_element("css selector","input[type='checkbox']")
# total_count=0
# for i in checbox:
#     total_count+=1
# print("total check box",total_count)
#
# # driver.find_element("css selector","#name").send_keys("dinu malik")
