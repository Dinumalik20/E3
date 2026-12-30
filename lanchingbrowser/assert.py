from selenium.webdriver import Chrome,ChromeOptions
from time import  sleep

from selenium.webdriver.common.by import By

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# mobile_textfiled=driver.find_element(By.CSS_SELECTOR,"#phone")
# max_length=int(mobile_textfiled.get_attribute("maxlength"))
# assert max_length==10,"testcase failed"
# print("test case passed")


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
#
# driver.save_screenshot("homepage.png")
# driver.close()


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# name_textfield=driver.find_element(By.CSS_SELECTOR,"#name")
# name_max=int(name_textfield.get_attribute("maxlength"))
# name_visible=(name_textfield.get_attribute("placeholder"))
# assert name_max==15,"test cased failed"
# print("test case passed")
# assert name_visible=="Enter Name","test failed"
# print("test case passed")
# name_textfield.send_keys("dinu malik")
# sleep(3)
# email_text=driver.find_element(By.CSS_SELECTOR," #email")
# email_visible=(email_text.get_attribute("Enter EMail"))
# mail_max=int(email_text.get_attribute("maxlength"))
# assert email_visible=="Enter EMail","test cased failed"
# print("test case passed")
# assert mail_max==25,"test case failed"
# print("test case passed")
# email_text.send_keys("dinumalik@1234")
# sleep(3)
# mobile_textfiled=driver.find_element(By.CSS_SELECTOR,"#phone")
# max_length=int(mobile_textfiled.get_attribute("maxlength"))
# assert max_length==10,"testcase failed"
# print("test case passed")


from datetime import datetime



# current_date_time=datetime.now()
# print(current_date_time)
#
# time_stamp=datetime.now().strftime("%d-%m-%Y %H-%M,%S")
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://practicetestautomation.com/practice-test-login/")
# sleep(3)
# path= "E:\E3\defect"
# driver.save_screenshot(f"{path}/{time_stamp}.png")

def screenshot():
    path="E:\E3\defect"
    from datetime import datetime
    time_stamp=datetime.now().strftime("%d-%m-%Y %H-%M,%S")
    driver.save_screenshot(f"{path}/{time_stamp}.png")
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://practicetestautomation.com/practice-test-login/")
driver.maximize_window()
sleep(3)

assert "Login" in driver.title,screenshot()
print("login page display")

username=driver.find_element(By.CSS_SELECTOR,"#username")
assert username.is_displayed(),screenshot()
username.send_keys("incorrect username")
password=driver.find_element(By.CSS_SELECTOR,"#password")
assert password.is_displayed(),screenshot()
password.send_keys("Password123 ")

submit=driver.find_element(By.CSS_SELECTOR,"#submit")
assert submit.is_displayed(),screenshot()
submit.click()
msg=driver.find_element(By.CSS_SELECTOR,"#error")
assert msg.is_displayed(),screenshot()
print("error msg msg dispaly")

sleep(3)
print("test case passed")
driver.quit()























