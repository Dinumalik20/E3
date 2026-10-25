from selenium.webdriver import Chrome,ChromeOptions
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# driver.find_element("id","twotabsearchtextbox").send_keys("iphone")
# sleep(3)
# driver.find_element("id","nav-search-submit-button").click()
#
# if "Iphone" in driver.title.lower():
#     print("test case passed")
# else:
#     print("test case failed")
# sleep(2)
#
# driver.quit()


# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# driver.find_element("id","name").send_keys("dinu malik")
# sleep(2)
# driver.find_element("id","email").send_keys("dinumalik432@gmail.com")
# sleep(2)
# driver.find_element("id","phone").send_keys("9078779803")
# sleep(2)
# driver.find_element("id","textarea").send_keys("bangalore")
# sleep(2)
# driver.find_element("id","male").click()
# sleep(2)
# driver.find_element("id","sunday").click()
# sleep(2)
# if "Automation Testing Practice" in driver.title:
#     print("test case passed")
# else:
#     print("test case failed")
# sleep(2)
# driver.quit()


from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("file:///D:/E3/SeleniumPratice/pre_requesties/login.html")
driver.maximize_window()
sleep(3)
driver.find_element("name","username").send_keys("David")
sleep(2)
driver.find_element("name","pass").send_keys("2426")
sleep(2)
driver.close()

