

from selenium.webdriver.common.by import By
from time import sleep
def test_register(setup):
    driver=setup
    driver.find_element(By.CSS_SELECTOR,".ico-register").click()
    print(driver.title)
    sleep(3)