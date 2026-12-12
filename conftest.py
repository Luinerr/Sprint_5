import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from faker import Faker
from requests import post
from requests.exceptions import Timeout

from src.constants import HOME_URL, SIGNUP_URL
from src.locators import *


@pytest.fixture()
def driver():
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--window-size=1440,900')
    driver = webdriver.Chrome(options)
    yield driver
    driver.quit()

@pytest.fixture(autouse=True)
def open_main_page(driver):
    driver.get(HOME_URL)

@pytest.fixture()
def generate_login_and_password():
    fake = Faker()
    list_data = [fake.email(), fake.password()]
    return list_data

@pytest.fixture()
def create_user_account(generate_login_and_password):
    user_data = generate_login_and_password
    data = {
        'email': f'{user_data[0]}',
        'password': f'{user_data[1]}',
        'submitPassword': f'{user_data[1]}',
    }
    for attempt in range(4):
        try:
            post(SIGNUP_URL, data=data, timeout=15)
            break
        except Timeout:
            if attempt == 3:
                raise
    return user_data

@pytest.fixture()
def login_to_created_account(driver, create_user_account):
    wait = WebDriverWait(driver, 10)
    wait.until(EC.element_to_be_clickable(BUTTON_LOGIN_AND_REGISTRATION_XPATH)).click()

    email, password = create_user_account
    wait.until(EC.visibility_of_element_located(INPUT_EMAIL_XPATH)).send_keys(email)
    wait.until(EC.visibility_of_element_located(INPUT_PASSWORD_XPATH)).send_keys(password)
    wait.until(EC.element_to_be_clickable(BUTTON_LOGIN_XPATH)).click()
    wait.until(EC.visibility_of_element_located(TEXT_USER_NAME_XPATH))
