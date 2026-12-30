from selenium.webdriver import Chrome,ChromeOptions
from time import  sleep

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.CSS_SELECTOR,"#alertBtn").click()
# sleep(3)
# alert=driver.switch_to.alert
# print("message",alert.text)
# alert.accept()
# # alert.dismiss()
# sleep(2)
# driver.quit()

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(2)
# driver.find_element(By.CSS_SELECTOR,"#confirmBtn").click()
# alert=driver.switch_to.alert
# sleep(2)
# alert.accept()
# sleep(2)
# # alert.dismiss()
# driver.quit()


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# driver.find_element(By.CSS_SELECTOR,"#promptBtn").click()
# sleep(3)
# alert=driver.switch_to.alert
# prompt="dinu"
# alert.send_keys(prompt)
# alert.accept()
# sleep(2)
# msg=driver.find_element(By.CSS_SELECTOR,"#demo").text
# if prompt in msg:
#     print("prompt passed")
# else:
#     print("prompt not passed")
# sleep(3)
# driver.quit()
#

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://admin:admin@the-internet.herokuapp.com/digest_auth")
# driver.maximize_window()
# print(driver.title)
# sleep(3)
# driver.quit()

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.ksrtc.in/")
# driver.maximize_window()
# sleep(3)
# driver.find_element(By.CSS_SELECTOR,"#submitSearch").click()
# sleep(3)
# alert=driver.switch_to.alert
# alert.accept()
# sleep(3)




# opts=ChromeOptions()
# # opts.add_argument("--disable-notifications")
# # driver=Chrome(opts)
# # driver.get("https://www.yatra.com/")
# # driver.maximize_window()
#
# opts.add_argument("--incognito")
# driver=Chrome(opts)
# driver.maximize_window()
# sleep(3)
#
#
# opts.add_argument("--start-maximized")
# driver=Chrome(opts)

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# opts.add_argument("--start-maximized")
# path=r"H:\My Drive\Pi7_Tool_Document from Dinu Malik (1).pdf"
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# sleep(2)
# upload_vtn=driver.find_element(By.CSS_SELECTOR,"#singleFileInput")
# upload_vtn.send_keys(path)
# driver.find_element(By.XPATH,"//button[text()='Upload Single File']").click()


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# opts.add_argument("--start-maximized")
# path1=r"H:\My Drive\Pi7_Tool_Document from Dinu Malik (1).pdf"
# path2=r"H:\My Drive\Pi7_Tooll_ImageToPDF 07-08-2026 12.21.07 (1).pdf"
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# sleep(2)
# upload_vtn=driver.find_element(By.CSS_SELECTOR,"#multipleFilesInput")
# upload_vtn.send_keys(path1)
# upload_vtn.send_keys(path2)
# driver.find_element(By.XPATH,"//button[text()='Upload Multiple Files']").click()


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# opts.add_argument("--start-maximized")
# prefs={
#     "safebrowsing.enabled":True
# }
# opts.add_experimental_option("prefs",prefs)
# driver=Chrome(opts)
# driver.get("https://www.python.org/downloads/")
# sleep(3)
# driver.find_element(By.XPATH,"//a[text()='Download Python install manager']").click()
#
#
#
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# opts.add_argument("--start-maximized")
# prefs={
#     "safebrowsing.enabled":True
#     "default_directory":r"E:\E3\python"
# }
# opts.add_experimental_option("prefs",prefs)
# driver=Chrome(opts)
# driver.get("https://www.python.org/downloads/")
# sleep(3)
# driver.find_element(By.XPATH,"//a[text()='Download Python install manager']").click()


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# opts.add_argument("--start-maximized")
# driver=Chrome(opts)
# driver.get("https://www.naukri.com/")
# sleep(3)
# path= "D:\\Dinu_Malik_Resume_v2.pdf"
# register=driver.find_element(By.XPATH,"//a[text()='Register']")
# register.click()
# sleep(3)
# name=driver.find_element(By.CSS_SELECTOR,"#name")
# name.send_keys("dinu malik")
# sleep(2)
# driver.find_element(By.CSS_SELECTOR,"#email").send_keys("dinu@1234gmail.com")
# sleep(2)
# driver.find_element(By.CSS_SELECTOR,"#password").send_keys("dinu1234")
# sleep(2)
# driver.find_element(By.CSS_SELECTOR,"#mobile").send_keys("9078779805")
# sleep(2)
# driver.find_element(By.XPATH,"(//div[@class='textWrap'])[1]").click()
# sleep(2)
# up_btn=driver.find_element(By.CSS_SELECTOR,"#resumeUpload")
# up_btn.send_keys(path)
# sleep(3)
# driver.find_element(By.XPATH,"(//i[@aria-hidden='true'])[4]").click()
# sleep(3)
# driver.find_element(By.XPATH,"//button[text()='Register now']").click()
# driver.quit()


# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# sleep(3)
# links=driver.find_elements(By.XPATH,"//h3[text()='Follow us']/..//a")
# print(links)
# #list of webelement address
# for i in range(len(links)):
#     if i!=2:
#         links[i].click()
# window_addrsses=driver.window_handles
# sleep(3)
# print(window_addrsses)
# #list of all tab addresses
# for i in window_addrsses:
#     driver.switch_to.window(i)
#     print(driver.title)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# driver.switch_to.new_window("tab")
# window_addrsses=driver.window_handles
# driver.switch_to.window(window_addrsses[1])
# driver.get("https://www.wikipedia.org/")

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# sleep(3)
# links=driver.find_elements(By.XPATH,"//div[text()='Connect with Us']/..//li")
# print(links)
# for i in range(len(links)):
#     links[i].click()
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# sleep(3)
# links=driver.find_elements(By.XPATH,"//h3[text()='Follow us']/..//a")
# print(links)
# for i in range(len(links)):
#     if i!=2:
#         links[i].click()
# sleep(3)
# window_address=driver.window_handles
# print(window_address)
# for i in window_address:
#     driver.switch_to.window(i)
#     print(driver.title)
#     print(driver.current_url)
#     driver.close()
# sleep(3)

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# button=driver.find_element(By.CSS_SELECTOR,"#PopUp")
# button.click()
# sleep(2)
# window_adress=driver.window_handles
# for i in window_adress:
#     driver.switch_to.window(i)
# sleep(3)
# driver.find_element(By.CSS_SELECTOR,".getStarted_Sjon").click()
# sleep(2)
# driver.quit()


# from selenium.webdriver.common.action_chains import ActionChains
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://www.myntra.com/")
# driver.maximize_window()
# sleep(3)
# men=driver.find_element(By.XPATH,"(//a[text()='Men'])[1]")
# action=ActionChains(driver)
# action.move_to_element(men).perform()
# driver.find_element(By.XPATH," //span[text()='Sweatshirts For Men']").click()
#
from selenium.webdriver.common.action_chains import ActionChains
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("")
# driver.maximize_window()
# sleep(3)
# point=driver.find_element(By.XPATH,"//button[text()='Point Me']")
# action=ActionChains(driver)
# action.move_to_element(point).perform()
# driver.find_element(By.XPATH,"//a[text()='Mobiles']").click()


# from selenium.webdriver.common.action_chains import ActionChains
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://demoapps.qspiders.com/ui/dragDrop/dragToCorrect?sublist=2")
# driver.maximize_window()
# sleep(3)
# mobile_char=driver.find_element(By.XPATH,"//div[text()='Mobile Charger']")
# mobile_cover=driver.find_element(By.XPATH,"//div[text()='Mobile Cover']")
# mobile_acces=driver.find_element(By.XPATH,"//div[text()='Mobile Accessories']")
# laptop_char=driver.find_element(By.XPATH,"//div[text()='Laptop Charger']")
# laptop_cov=driver.find_element(By.XPATH,"//div[text()='Laptop Cover']")
# laptop_ass=driver.find_element(By.XPATH,"//div[text()='Laptop Accessories']")
# action=ActionChains(driver)
# # action.drag_and_drop(mobile_char,mobile_acces).perform()
# # action.drag_and_drop(mobile_cover,mobile_acces).perform()
# # action.drag_and_drop(laptop_char,laptop_ass).perform()
# # action.drag_and_drop(laptop_cov,laptop_ass).perform()
# Data=[
#     (mobile_char,mobile_acces),
#     (mobile_cover,mobile_acces),
#     (laptop_cov,laptop_ass),
#     (laptop_char,laptop_ass)
# ]
# for source,destination in Data:
#     action.drag_and_drop(source,destination).perform()
#     sleep(1)

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# sleep(3)
# click=driver.find_element(By.XPATH,"//button[text()='Copy Text']")
# actions=ActionChains(driver)
# actions.double_click(click).p
# sleep(2)

# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://demo.guru99.com/test/simple_context_menu.html")
# driver.maximize_window()
# sleep(3)
# right=driver.find_element(By.XPATH,"//span[text()='right click me']")
# action=ActionChains(driver)
# action.context_click(right).perform()
# right_clickoption=driver.find_elements(By.CSS_SELECTOR,".context-menu-list span")
# for i in right_clickoption:
#     print(i.text)
#     if i.text== 'Edit':
#         i.click()
#         break
# sleep(3)
# alert_text=driver.switch_to.alert.text
# print(alert_text)
# driver.switch_to.alert.accept()
# sleep(3)
# driver.quit()
#
#
# opts=ChromeOptions()
# opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://demo.guru99.com/test/simple_context_menu.html")
# driver.maximize_window()
# sleep(3)
# click_hold=driver.find_element(By.XPATH,"#circle")
# action=ActionChains(driver)
# action.click_and_hold(click_hold).perform()
# sleep(3)
# action.release(click_hold).perform()


opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://demowebshop.tricentis.com/register")
driver.maximize_window()
sleep(3)
# tab_actions
first_name=driver.find_element(By.ID,"FirstName")
# first_name.send_keys("dinu")
# first_name.send_keys(Keys.TAB)
# sleep(3)
# driver.switch_to.active_element.send_keys("malik")

# backspace action>

# first_name.send_keys("dinu amlik")
# for i in range(3):
#     first_name.send_keys(Keys.BACKSPACE)

# first_name.send_keys("dinu")
# first_name.send_keys(Keys.CONTROL,"a")
# first_name.send_keys(Keys.CONTROL,"C")
# first_name.send_keys(Keys.TAB)
# driver.switch_to.active_element.send_keys(Keys.CONTROL,"v")

products = ['watches',
            'mobiles',
            'AC',
            'washing machine',
            'TV',
            'cameras',
            'fridge',
            'shirts',
            ]

from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from time import sleep

opts = ChromeOptions()
opts.add_experimental_option("detach",True)

def screenshot(driver  ):
    from datetime import datetime
    path = "./ProductsImages"
    time_stamp = datetime.now().strftime("%d-%m-%y %H-%M-%S")
    driver.save_screenshot(f'{path}/{time_stamp}.png')

driver = Chrome(opts)
driver.get("https://www.amazon.in/")
driver.maximize_window()
sleep(3)

for i in products:
    search  = driver.find_element(By.CSS_SELECTOR,"input[id='twotabsearchtextbox']")
    search.clear()
    search.send_keys(i)
    search.submit()
    print(driver.title)
    screenshot(driver)
    driver.back()

print("Data Driven Testing is completed")
sleep(3)
driver.quit()




