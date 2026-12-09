import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
from requests import ConnectTimeout, post
from selenium.webdriver.common.by import By
from src.locators import *


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

@pytest.fixture(autouse=True)
def open_main_page(driver):
    driver.get('https://qa-desk.education-services.ru')

@pytest.fixture()
def generate_login_and_password():
    fake = Faker()
    list_data = [fake.email(), fake.password()]
    return list_data

@pytest.fixture()
def create_user_account(generate_login_and_password):
    user_data = generate_login_and_password
    url = 'https://qa-desk.education-services.ru/api/signup'
    data = {
        'email': f'{user_data[0]}',
        'password': f'{user_data[1]}',
        'submitPassword': f'{user_data[1]}',
    }
    for attempt in range(4):
        try:
            response = post(url, data=data, timeout=15)
            assert response.status_code == 201, 'Error on creation account'
            break
        except ConnectTimeout:
            if attempt == 3:
                raise
    return user_data

@pytest.fixture()
def login_to_created_account(driver, create_user_account):
    #Открываем вход и регистрация, открываем форму регистрации
    driver.find_element(By.XPATH, BUTTON_LOGIN_AND_REGISTRATION_XPATH).click()
    WebDriverWait(driver, 5).until(
        EC.all_of(
            EC.visibility_of_element_located((By.XPATH, BUTTON_NO_ACCOUNT_XPATH)),
            EC.visibility_of_element_located((By.XPATH, BUTTON_NO_ACCOUNT_XPATH))
        )
    )

    #Заполняем поля и авторизовываемся
    data_login_password = create_user_account
    driver.find_element(By.XPATH, INPUT_EMAIL_XPATH).send_keys(data_login_password[0])
    driver.find_element(By.XPATH, INPUT_PASSWORD_XPATH).send_keys(data_login_password[1])
    driver.find_element(By.XPATH, BUTTON_LOGIN_XPATH).click()
    