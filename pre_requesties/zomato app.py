# def zomato(fullname,email):
#     from selenium.webdriver import Chrome, ChromeOptions
#     from time import sleep
#     opts = ChromeOptions()
#     opts.add_experimental_option("detach", True)
#     driver = Chrome(opts)
#     driver.get("https://www.zomato.com/bangalore/delivery")
#     driver.maximize_window()
#     sleep(3)
#     if "https://www.zomato.com/bangalore/delivery" == driver.current_url:
#         print("1st test case passed")
#     else:
#         print("test case failed")
#     sleep(3)
#
#     driver.find_element("xpath", "//button[text()='Sign up']").click()
#     if "Sign up" in driver.page_source:
#         print("page display")
#     else:
#         print("page source not display")
#     driver.find_element("xpath","(//input[@class='sc-1kuna1b-9 Myubz'])[1]").send_keys(fullname)
#     sleep(3)
#     driver.find_element("xpath","//input[@class='sc-1kuna1b-9 Myubz']").send_keys(email)
#     sleep(3)
#     driver.find_element("xpath","//input[@class='sc-p87mvl-1 eYvnmb']").click()
#     sleep(2)
#     driver.find_element("xpath","//button[@class='sc-18y42op-1 jjShOi']").click()
#
#
# zomato("dinu","dinu@123gmail.com"
def login(phone,otp):
    from selenium.webdriver import Chrome, ChromeOptions
    from time import sleep
    opts = ChromeOptions()
    opts.add_experimental_option("detach", True)
    driver = Chrome(opts)
    driver.get("https://www.zomato.com/bangalore/delivery")
    driver.maximize_window()
    sleep(3)
    if "https://www.zomato.com/bangalore/delivery" == driver.current_url:
        print("1st test case passed")

    else:
        print("test case failed")
    sleep(3)
    driver.find_element("xpath", "//button[text()='Log in']").click()
    sleep(3)
    frame1 = driver.find_element("xpath", "//iframe[@id='auth-login-ui']")
    driver.switch_to.frame(frame1)
    sleep(2)
    search = driver.find_element("xpath", "//input[@type='number']")
    search.click()
    sleep(2)
    search.send_keys("907877990")
login(56248)
