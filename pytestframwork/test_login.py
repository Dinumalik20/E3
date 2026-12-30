
from selenium.webdriver.common.by import By
from time import sleep
def test_login(setup):
    driver=setup
    driver.find_element(By.CSS_SELECTOR,".ico-login").click()
    driver.find_element(By.CSS_SELECTOR, "#Email").send_keys("dinu01@gmail.com")
    driver.find_element(By.CSS_SELECTOR, "#Password").send_keys("dinu123")
    driver.find_element(By.CSS_SELECTOR, ".button-1.login-button").click()
    print(driver.title)
    sleep(3)