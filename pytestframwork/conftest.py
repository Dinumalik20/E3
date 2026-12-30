from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from time import sleep
import pytest
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
@pytest.fixture()
def setup():
    driver=Chrome(opts)
    driver.get("https://demowebshop.tricentis.com/")
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()