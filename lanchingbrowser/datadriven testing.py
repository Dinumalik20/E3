# products = ['watches',
#             'mobiles',
#             'AC',
#             'washing machine',
#             'TV',
#             'cameras',
#             'fridge',
#             'shirts',
#             ]
# from selenium.webdriver import Chrome,ChromeOptions
# from selenium.webdriver.common.by import By
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# def screenshot(driver):
#     path="E:\E3\defect"
#     from datetime import datetime
#     time_stamp=datetime.now().strftime("%d-%m-%Y %H-%M,%S")
#     driver.save_screenshot(f"{path}/{time_stamp}.png")
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
#
# for i in products:
#     search=driver.find_element(By.CSS_SELECTOR,"input[id='twotabsearchtextbox']")
#     search.clear()
#     search.send_keys(i)
#     search.submit()
#     print(driver.title)
#     screenshot(driver)
#     driver.back()
# sleep(2)
# print("completed")
# driver.quit()


# products = ['watches',
#             'mobiles',
#             'AC',
#             'washing machine',
#             'TV',
#             'cameras',
#             'fridge',
#             'shirts',
#             ]
# from selenium.webdriver import Chrome,ChromeOptions
# from selenium.webdriver.common.by import By
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# def screenshot(driver):
#     path = "E:\E3\defect"
#     from datetime import datetime
#     time_stamp=datetime.now().strftime("%d-%m-%Y %H-%M,%S")
#     driver.save_screenshot(f"{path}/{time_stamp}.png")
# driver=Chrome(opts)
# driver.get("https://www.flipkart.com/")
# driver.maximize_window()
# sleep(3)
# for i in products:
#     search=driver.find_element(By.XPATH,"(//input[@class='nw1UBF v1zwn26'])[1]")
#     search.clear()
#     search.send_keys(i)
#     search.submit()
#     print(driver.title)
#     screenshot(driver)
# sleep(3)
# driver.quit()
# credentials={
#     ('dinu01@gmail.com','dinu123'):"Demo Web Shop",
#     ('nadim08@gmail.com','nadim12'):"Demo Web Shop. Login",
#     ('chandan@gmail.com','chandan23'):"Demo Web Shop",
#     ('admin@gmail.com','adimu123'):"Demo Web Shop. Login"
# }
# from selenium.webdriver import Chrome,ChromeOptions
# from selenium.webdriver.common.by import By
# from time import sleep
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# #
# def screenshot(driver):
#     path = "E:\E3\defect"
#     from datetime import datetime
#     time_stamp=datetime.now().strftime("%d-%m-%Y %H-%M,%S")
#     driver.save_screenshot(f"{path}/{time_stamp}.png")
#
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# sleep(3)
# login_link=driver.find_element(By.XPATH,'//a[@href="/login"]')
# login_link.click()
# sleep(2)
#
#
# for cred,er in credentials:
#     email = driver.find_element(By.CSS_SELECTOR, "#Email")
#     password = driver.find_element(By.CSS_SELECTOR, "#Password")
#     login_btn = driver.find_element(By.XPATH, "//a[text()='Log in']")
#     email.clear()
#     email.send_keys(cred[0])
#     password.clear()
#     password.send_keys(cred[1])
#     login_btn.click()
#     try:
#         assert driver.title==er
#         print("test case passed")
#     except:
#         print("test case failed")
#         screenshot(driver)
#     try:
#         if driver.find_element(By.XPATH,"//a[text()='Log out']").is_displayed():
#             sleep(2)
#             driver.find_element(By.XPATH, "//a[text()='Log out']").click()
#             sleep(2)
#             driver.find_element(By.XPATH,'//a[@href="/login"]').click()
#     except:
#         pass
# sleep(3)
# driver.quit()

credintials =  {
    ("dinu01@gmail.com","dinu123"):"Demo Web Shop",
    ("dorababu@gmail.com","babu123"):"Demo Web Shop. Login",
    ("chaithu@gmail.com","chaithu123"):"Demo Web Shop",
    ("santhosh@gmail.com","santhosh123"):"Demo Web Shop. Login",

}

from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from time import sleep

opts = ChromeOptions()
opts.add_experimental_option("detach",True)

driver = Chrome(opts)
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
sleep(3)
driver.find_element(By.CSS_SELECTOR,"a[href='/login']").click()
sleep(2)

def screenshot(driver  ):
    from datetime import datetime
    path = "E:\E3\defect"
    time_stamp = datetime.now().strftime("%d-%m-%y %H-%M-%S")
    driver.save_screenshot(f'{path}/{time_stamp}.png')



for cred,er in credintials.items():
    email = driver.find_element(By.CSS_SELECTOR,"#Email")
    password = driver.find_element(By.CSS_SELECTOR,"#Password")
    login_btn = driver.find_element(By.CSS_SELECTOR,"input[value='Log in']")
    email.clear()
    email.send_keys(cred[0])
    password.clear()
    password.send_keys(cred[1])
    login_btn.click()
    try:
        assert driver.title == er,screenshot(driver)
        print("Test Case Passed")
    except:
        print("Test Case Failed")

    try:
        if driver.find_element(By.CSS_SELECTOR,"a[href='/logout']").is_displayed():
            sleep(2)
            driver.find_element(By.CSS_SELECTOR,"a[href='/logout']").click()
            sleep(2)
            driver.find_element(By.CSS_SELECTOR, "a[href='/login']").click()
    except:
        pass
sleep(3)
driver.quit()





















