from selenium.webdriver import Chrome, ChromeOptions
from selenium.webdriver.common.by import By
from time import sleep
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
browser=Chrome(opts)
browser.maximize_window()
browser.get("https://www.amazon.in/")
sleep(1)

fresh=browser.find_element(By.XPATH,'//a[text()="Mobiles"]')
fresh.click()
sleep(2)
browser.close()
laptops = browser.find_element(
    By.XPATH, '//a[span[normalize-space()="Laptops & Accessories"]]'
)
laptops.click()