# from fileinput import filename
# >>> PYTEST -vs -m "markername" filename()
# pytest -vs -m "markername1 and markername2" filename
# pytest -vs -m "markername1 or markername2"filename()
# pytest -vs -m "not markername and not markername"filename.py
import pytest
#function level
# import  pytest
# @pytest.mark.Smoke
# @pytest.mark.High
# def test_login():
#     print("login sucsessfully")
# @pytest.mark.Smoke
# @pytest.mark.High
# def test_sign_up():
#     print("sign up sucsessfully")
# @pytest.mark.Low
# def test_contact():
#     print("contacted  sucsessfully")
# @pytest.mark.Low
# def test_about():
#     print("about sucsessfully")

# import pytest
# @pytest.mark.Smoke
# def test_add_to_cart():
#     print("add to cart sucsessfuly")
# @pytest.mark.Smoke
# def test_home_page():
#     print("navigate homepage sucsessfully")
# @pytest.mark.High
# def test_payment():
#     print("payment sucess fully")


# import pytest
# @pytest.mark.Sanity
# def test_product_order():
#     print("order sucessfully")
# @pytest.mark.Regression
# def test_payment():
#     print("payment sucsess fully")


# import pytest
# @pytest.mark.Sanity
# def test_product_order():
#     print("order sucessfully")
# @pytest.mark.Regression
# def test_payment():
#     print("payment sucsess fully")
# @pytest.mark.Smoke
# def test_product():
#     print("product page sucsessfilly")







# import pytest
#
#
# # =====================================
# # 1. SMOKE MARKER
# # =====================================
#
# @pytest.mark.smoke
# class TestSmoke:
#
#     def test_login(self):
#         print("Smoke - Login")
#
#     def test_signup(self):
#         print("Smoke - Signup")
#
#     def test_homepage(self):
#         print("Smoke - Homepage")
#
#
# # =====================================
# # 2. SANITY AND REGRESSION
# # =====================================
#
# @pytest.mark.sanity
# class TestSanity:
#
#     def test_profile(self):
#         print("Sanity - Profile")
#
#     def test_search(self):
#         print("Sanity - Search")
#
#
# @pytest.mark.regression
# class TestRegression:
#
#     def test_payment(self):
#         print("Regression - Payment")
#
#     def test_logout(self):
#         print("Regression - Logout")
#
#
# # =====================================
# # 3. SMOKE OR REGRESSION
# # Already covered by TestSmoke and TestRegression
#
#
# # =====================================
# # 4. BOTH SMOKE AND REGRESSION
# # =====================================
#
# @pytest.mark.smoke
# @pytest.mark.regression
# class TestBothMarkers:
#
#     def test_login_payment(self):
#         print("Smoke and Regression - Login Payment")
#
#     def test_order(self):
#         print("Smoke and Regression - Order")
#
#
# # =====================================
# # 5. SLOW MARKER
# # =====================================
#
# @pytest.mark.slow
# class TestSlow:
#
#     def test_download(self):
#         print("Slow - Download")
#
#     def test_upload(self):
#         print("Slow - Upload")
#
#
# # =====================================
# # 8. 10 TEST CASES
# # 4 SMOKE, 3 SANITY, 3 REGRESSION
# # =====================================
#
# @pytest.mark.smoke
# class TestSmoke10:
#
#     def test_smoke_login(self):
#         print("Smoke 1")
#
#     def test_smoke_signup(self):
#         print("Smoke 2")
#
#     def test_smoke_home(self):
#         print("Smoke 3")
#
#     def test_smoke_logout(self):
#         print("Smoke 4")
#
#
# @pytest.mark.sanity
# class TestSanity10:
#
#     def test_sanity_profile(self):
#         print("Sanity 1")
#
#     def test_sanity_search(self):
#         print("Sanity 2")
#
#     def test_sanity_cart(self):
#         print("Sanity 3")
#
#
# @pytest.mark.regression
# class TestRegression10:
#
#     def test_reg_payment(self):
#         print("Regression 1")
#
#     def test_reg_order(self):
#         print("Regression 2")
#
#     def test_reg_refund(self):
#         print("Regression 3")
#
#
# # =====================================
# # 9. CRITICAL MARKER
# # =====================================
#
# @pytest.mark.critical
# class TestCritical:
#
#     def test_critical_login(self):
#         print("Critical Login")
#
#     def test_critical_payment(self):
#         print("Critical Payment")
#
#
# # =====================================
# # 10. QA, UAT, PROD
# # =====================================
#
# @pytest.mark.qa
# class TestQA:
#
#     def test_qa_login(self):
#         print("QA Login")
#
#     def test_qa_payment(self):
#         print("QA Payment")
#
#
# @pytest.mark.uat
# class TestUAT:
#
#     def test_uat_login(self):
#         print("UAT Login")
#
#
# @pytest.mark.prod
# class TestPROD:
#
#     def test_prod_login(self):
#         print("PROD Login")
#
#
# # =====================================
# # 11. PAYMENT MARKER
# # =====================================
#
# @pytest.mark.payment
# class TestPayment:
#
#     def test_upi(self):
#         print("UPI Payment")
#
#     def test_card(self):
#         print("Card Payment")
#
#     def test_net_banking(self):
#         print("Net Banking")
#
#
# # =====================================
# # 12. POSITIVE AND NEGATIVE
# # =====================================
#
# @pytest.mark.positive
# class TestPositive:
#
#     def test_valid_login(self):
#         print("Positive Login")
#
#     def test_valid_signup(self):
#         print("Positive Signup")
#
#
# @pytest.mark.negative
# class TestNegative:
#
#     def test_invalid_login(self):
#         print("Negative Login")
#
#     def test_invalid_password(self):
#         print("Negative Password")
#
#
# # =====================================
# # 13. DATABASE EXCEPT ONE TEST
# # =====================================
#
# @pytest.mark.database
# class TestDatabase:
#
#     def test_insert(self):
#         print("Database Insert")
#
#     def test_update(self):
#         print("Database Update")
#
#     def test_delete(self):
#         print("Database Delete")
#
#     def test_fetch(self):
#         print("Database Fetch")
#
#
# # =====================================
# # 14. SKIP EXECUTION MARKER
# # =====================================
#
# @pytest.mark.skip_execution
# class TestSkipExecution:
#
#     def test_skip_payment(self):
#         print("Skip Payment")
#
#     def test_skip_refund(self):
#         print("Skip Refund")
#
#
# # =====================================
# # 15. SMOKE EXCEPT REGRESSION
# # Covered by TestBothMarkers, TestSmoke and TestRegression
# # =====================================
#
#
# # =====================================
# # 16. CHROME AND FIREFOX
# # =====================================
#
# @pytest.mark.browser_chrome
# class TestChrome:
#
#     def test_chrome_login(self):
#         print("Chrome Login")
#
#     def test_chrome_signup(self):
#         print("Chrome Signup")
#
#
# @pytest.mark.browser_firefox
# class TestFirefox:
#
#     def test_firefox_login(self):
#         print("Firefox Login")
#
#
# # =====================================
# # 17. HIGH AND LOW PRIORITY
# # =====================================
#
# @pytest.mark.priority_high
# class TestHighPriority:
#
#     def test_high_login(self):
#         print("High Priority Login")
#
#     def test_high_payment(self):
#         print("High Priority Payment")
#
#
# @pytest.mark.priority_low
# class TestLowPriority:
#
#     def test_low_footer(self):
#         print("Low Priority Footer")
#
#     def test_low_about(self):
#         print("Low Priority About")
#
#
# # =====================================
# # 18. MOBILE AND WEB
# # =====================================
#
# @pytest.mark.mobile
# class TestMobile:
#
#     def test_mobile_login(self):
#         print("Mobile Login")
#
#     def test_mobile_payment(self):
#         print("Mobile Payment")
#
#
# @pytest.mark.web
# class TestWeb:
#
#     def test_web_login(self):
#         print("Web Login")
#
#     def test_web_payment(self):
#         print("Web Payment")
#
#
# # =====================================
# # 19. LOGIN, LOGOUT, DASHBOARD, PAYMENT
# # =====================================
#
# @pytest.mark.login
# class TestLogin:
#
#     def test_valid_login(self):
#         print("Login")
#
#
# @pytest.mark.logout
# class TestLogout:
#
#     def test_logout(self):
#         print("Logout")
#
#
# @pytest.mark.dashboard
# class TestDashboard:
#
#     def test_dashboard(self):
#         print("Dashboard")
#
#
# @pytest.mark.payment
# class TestPaymentModule:
#
#     def test_module_payment(self):
#         print("Module Payment")

# import pytest
# def test_login():
#     print("login sucess")
# @pytest.mark.skip(reason="defect not fixed")
# def test_signup():
#     print("sign up sucsess")
# def test_contact():
#     print("contact sucess")
#
# browser="IE"
# def test_login():
#     print("login sucess")
# @pytest.mark.skipif(browser in ["IE","edge"],reason="os is no more")
# def test_signup():
#     print("sign up sucsess")
# def test_contact():
#     print("contact sucess")
#
#
# tid="234"
# def test_login():
#     print("login sucess")
# def test_signup():
#     print("sign up sucsess")
# @pytest.mark.xfail(tid in [222,123,235],reason="feature is not stable")
# def test_contact():
#     assert 10==10

# import pytest
# @pytest.mark.parametrize("a,b",[[10,20],[20,30],[40,50]])
# def test_add(a,b):
#     print(a+b)
# @pytest.mark.parametrize("name",['dinu'])
# def test_greet(name):
#     print(f"hello,{name} good morning")

from selenium.webdriver import Chrome

from xlrd import *

workbook=open_workbook("E:\E3\ExcelFiles\Demowebshop.xlsx")
sheet=workbook.sheet_by_name("Sheet1")
count=sheet.nrows
credentials={}
for i in range(1,count):
    data=sheet.row_values(i)
    credentials[data[0]]=data[1]
print(credentials)
@pytest.mark.parametrize("email,password",credentials.items())
def test_demo(email,password):
    driver=Chrome()
    driver.get("https://demowebshop.tricentis.com/login")
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.find_element("id","Email").send_keys(email)
    driver.find_element("id","Password").send_keys(password)
    driver.find_element("css selector",".button-1.login-button").click()
    driver.quit()













