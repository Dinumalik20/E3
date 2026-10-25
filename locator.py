from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("file:///D:/E3/SeleniumPratice/pre_requesties/login.html")
driver.maximize_window()
sleep(3)
driver.find_element("id","username").send_keys("dinu malik")

#way2
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("file:///D:/E3/SeleniumPratice/pre_requesties/login.html")
driver.maximize_window()
sleep(3)
driver.find_element("id","username").send_keys("5356")

# way3
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("file:///D:/E3/SeleniumPratice/pre_requesties/login.html")
driver.maximize_window()
sleep(3)
driver.find_element("id","a1").click()


opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("file:///D:/E3/SeleniumPratice/pre_requesties/login.html")
driver.maximize_window()
sleep(3)
driver.find_element("id","a5").send_keys("dinu")
#no

