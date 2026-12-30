from selenium.webdriver import Chrome,ChromeOptions
from Utillities.login_TC import *
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
opts.add_argument("--incognito")
path=r"E:\E3\ExcelFiles\Demowebshop.xlsx"

loc=read_locators(path,"Sheet2")
data=read_data(path,"Sheet1")

driver=Chrome(opts)
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
sleep(3)
assert driver.title=='Demo Web Shop'
print(" home page dispaly")
sleep(2)
driver.find_element(*loc["home_page_login_link"]).click()
assert driver.title=="Demo Web Shop. Login"
print("Login Page Disapleyd")

for cred,er in data.items():
    email=driver.find_element(*loc["login_page_email_text_field"])
    password=driver.find_element(*loc["login_page_password_text_field"])
    login_btn=driver.find_element("css selector",".button-1.login-button")
    email.clear()
    email.send_keys(cred[0])
    password.clear()
    password.send_keys(cred[1])
    login_btn.click()

    try:
        assert driver.title==er
        print("test case passed")
    except:
        print("test case failed")
    try:
        if driver.find_element(*loc["logout_page_btn"]).is_displayed():
         sleep(3)
         driver.find_element(*loc["logout_page_btn"]).click()
         sleep(3)
         driver.find_element(*loc["home_page_login_link"]).click()
    except:
        pass

sleep(3)
driver.quit()


