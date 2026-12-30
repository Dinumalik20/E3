import pytest

# 1:manually called
# @pytest.fixture()
# def greetings():
#     print("hi hello")
#
# def test_priya(greetings):
#     print("hey")
# def test_vijay(greetings):
#     print("hey dude")
# def test_bhuvan():
#     print("hey machan")

# 2:automatically:
# @pytest.fixture(autouse=True)
# def greetings():
#     print("hi hello")
#
# def test_priya():
#     print("hey")
# def test_vijay():
#     print("hey dude")
# def test_bhuvan():
#     print("hey machan")

# function level
# @pytest.fixture(autouse=True)
# def check():
#     print("checking sucessfully")
#     yield
#     print("closing the internet sucessfully")
# def test_login():
#     print("login sucess")
# def test_signup():
#     print("sign up sucessfuly")
# def test_contact():
#     print("contact sucess")

# method level
# @pytest.fixture(autouse=True)
# def check():
#     print("connection check sucessfully")
#     yield
#     print("conection close")
# class Testwhatapp():
#     def test_login(self):
#         print("login sucessfully")
#     def test_signup(self):
#         print("sign up sucessfully")
#     def test_message(self):
#         print("message sucessfully")
# class level
# @pytest.fixture(autouse=True,scope="class")
# def check():
#     print("connection check sucessfully")
#     yield
#     print("conection close")
# class Testwhatapp():
#     def test_login(self):
#         print("login sucessfully")
#     def test_signup(self):
#         print("sign up sucessfully")
#     def test_message(self):
#         print("message sucessfully")
# class Testinstagram():
#     def test_login(self):
#         print("login sucessfully")
#     def test_post(self):
#         print("post sucessfully")
#     def test_stories(self):
#         print("stories update sucessfully")


from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
from time import sleep
import pytest

# from pre_requesties import dropdown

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

def test_register(setup):
    driver=setup
    driver.find_element(By.CSS_SELECTOR,".ico-register").click()
    print(driver.title)

def test_login(setup):
    driver=setup
    driver.find_element(By.CSS_SELECTOR,".ico-login").click()
    driver.find_element(By.CSS_SELECTOR, "#Email").send_keys("dinu01@gmail.com")
    driver.find_element(By.CSS_SELECTOR, "#Password").send_keys("dinu123")
    driver.find_element(By.CSS_SELECTOR, ".button-1.login-button").click()
    print(driver.title)
    sleep(3)