import time
from behave import given, then
from selenium import webdriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

@given("user land on signup/login page")
def sign_up(context):
    context.driver = webdriver.Chrome()
    context.driver.get("https://staging.orgonize.com/auth/login")
    context.driver.maximize_window()
    time.sleep(2)

@then("user click on region")
def click_on_region(context):
    drop_down = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@class="parentWrapper"]/button'))
    )
    drop_down.click()
    time.sleep(3)

@then("user select the region")
def select_region(context):
    pakistan_option = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="1"]'))
    )
    time.sleep(3)
    pakistan_option.click()

@then("user Enter number")
def enter_phone_number(context):
    phone_input = WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@formcontrolname="PhoneNumber"]'))
    )
    phone_input.clear()
    phone_input.send_keys("03425254568")

@then(u'user select stay logged In')
def Logged_In(context):
    Stay_LoggedIn = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@class="checkbox-section"]/div'))
    )
    time.sleep(3)
    Stay_LoggedIn.click()

@then("user click on login/signup button")
def sign_up(context):
    login_button = WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[contains(@class, "btn-code") and contains(@class, "litButton")]'))
    )
    login_button.click()

@then(u'user enter otp')
def Enter_Otp(context):
    otp_fields = [
        ('firstDigit', '1'),
        ('secondDigit', '2'),
        ('thirdDigit', '3'),
        ('fourthDigit', '4'),
        ('fifthDigit', '5'),
        ('sixthDigit', '6')
    ]

    for name, digit in otp_fields:
        input_box = WebDriverWait(context.driver, 10).until(
            EC.presence_of_element_located((By.XPATH, f'//input[@formcontrolname="{name}"]'))
        )
        input_box.clear()
        input_box.send_keys(digit)


@then(u'user is on account screen')
def Account_screen(context):
    Account_Screen = WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@class="topBar dFlexRow"]/div/h2'))
    )
    time.sleep(3)

@then(u'user select account')
def Select_Account(context):
    Account_selection = WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@class="accountContainer ng-star-inserted"]/div'))
    )
    Account_selection.click()
    time.sleep(3)

@then(u'user click on login')
def login(context):
    Login_button =  WebDriverWait(context.driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@class="NextButton ng-star-inserted"]/button'))
    )
    time.sleep(3)
    Login_button.click()

@then(u'user is on Dashboard')
def Dash_board(context):
    Dash_Board = WebDriverWait(context.driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//*[@class="displayNone"]/p[1]'))
    )
    time.sleep(3)
