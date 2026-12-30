from selenium.webdriver import Chrome,ChromeOptions
from selenium.webdriver.common.by import By
opts=ChromeOptions()
opts.add_experimental_option("detach",True)
driver=Chrome(opts)
driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
driver.implicitly_wait(10)

class Testregister:
    def test_register_link(self):
        driver.find_element(By.CSS_SELECTOR,".ico-register").click()
    def test_male_radio_btn(self):
        driver.find_element(By.CSS_SELECTOR,"#gender-male").click()
    def test_firstname_tex_field(self):
        driver.find_element(By.CSS_SELECTOR,"#FirstName").send_keys("dinu")
    def test_last_name_texfield(self):
        driver.find_element(By.CSS_SELECTOR,"#LastName").send_keys("m")
    def test_email_texfield(self):
        driver.find_element(By.CSS_SELECTOR,"#Email").send_keys("dinu03@gmail.com")
    def test_password_texfield(self):
        driver.find_element(By.CSS_SELECTOR, "#Password").send_keys("dinu12")

    def test_confirm_password_texfield(self):
        driver.find_element(By.CSS_SELECTOR, "#ConfirmPassword").send_keys("dinu12")
    def test_register_btn(self):
        driver.find_element(By.CSS_SELECTOR,"#register-button").click()
    def test_logout_btn(self):
        driver.find_element(By.CSS_SELECTOR,".ico-logout").click()

class Testlogin:
    def test_login_link(self):
        driver.find_element(By.CSS_SELECTOR,".ico-login").click()
    def test_email(self):
        driver.find_element(By.CSS_SELECTOR,".email").send_keys("dinu03@gmail.com")
    def test_password(self):
        driver.find_element(By.CSS_SELECTOR,".password").send_keys("dinu12")
    def test_login_btn(self):
        driver.find_element(By.CSS_SELECTOR,".button-1.login-button").click()
