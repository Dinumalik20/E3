from idlelib.stackviewer import FrameTreeItem

from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from time import sleep

from selenium.webdriver.support.expected_conditions import text_to_be_present_in_element

opts=ChromeOptions()
opts.add_experimental_option("detach",True)
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.find_element(By.CSS_SELECTOR,".ico-login").click()
# driver.find_element(By.CSS_SELECTOR,"#Email").send_keys("dinu01@gmail.com")
# driver.find_element(By.CSS_SELECTOR,"#Password").send_keys("dinu123")
# driver.find_element(By.CSS_SELECTOR,".button-1.login-button").click()

# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# driver.implicitly_wait(10)
# driver.find_element(By.XPATH,"//a[text()='Twitter']").click()
# driver.switch_to.window(driver.window_handles[1])
# try:
#     assert driver.title=="nopCommerce (@nopCommerce) / X"
#     print("test case pased")
# except:
#     print("test case failed")
# driver.quit()

#title_iS
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# driver.implicitly_wait(10)
# wait=WebDriverWait(driver,10)
# driver.find_element(By.XPATH,"//a[text()='Twitter']").click()
# driver.switch_to.window(driver.window_handles[1])
# try:
#     wait.until(EC.title_is("nopCommerce (@nopCommerce) / X"))
#     assert driver.title=="nopCommerce (@nopCommerce) / X"
#     print("test case pased")
# except:
#     print("test case failed")
# driver.quit()



# url_to be
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# driver=Chrome(opts)
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# driver.implicitly_wait(10)
# wait=WebDriverWait(driver,10)
# try:
#     wait.until(EC.url_to_be("https://demowebshop.tricentis.com/"))
#     assert driver.current_url==("https://demowebshop.tricentis.com/")
#     print("test case passed")
# except:
#     print("test case passed")
#
# driver.quit()


# text_to_be_present_in_element:
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# driver=Chrome(opts)
# driver.get("https://www.amazon.in/")
# driver.maximize_window()
# driver.implicitly_wait(10)
# wait=WebDriverWait(driver,10)
# wait.until(EC.text_to_be_present_in_element(('xpath','//a[text()="Customer Service"]'),'Customer Service'))
# print("text verified")
# driver.quit()



#a visibility element located


from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver=Chrome(opts)
driver.get("https://demoapps.qspiders.com/ui/progress/timer?sublist=1")
driver.maximize_window()
driver.implicitly_wait(10)
wait=WebDriverWait(driver,10)
driver.find_element(By.XPATH,"input[placeholder='Enter time in seconds']").send_keys(3)



