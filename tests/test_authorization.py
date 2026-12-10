from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.locators import *

class TestRegistration:

    def test_login_exist_user(self, driver, create_user_account):
        #Открываем вход и регистрация, открываем форму регистрации
        driver.find_element(*BUTTON_LOGIN_AND_REGISTRATION_XPATH).click()
        WebDriverWait(driver, 5).until(
            EC.all_of(
                EC.visibility_of_element_located(BUTTON_NO_ACCOUNT_XPATH)
            )
        )

        data_login_password = create_user_account
        driver.find_element(*INPUT_EMAIL_XPATH).send_keys(data_login_password[0])
        driver.find_element(*INPUT_PASSWORD_XPATH).send_keys(data_login_password[1])
        driver.find_element(*BUTTON_LOGIN_XPATH).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(IMAGE_USER_AVATAR_XPATH))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(TEXT_USER_NAME_XPATH)).text == 'User.'

    def test_logout_exist_user(self, driver, login_to_created_account):
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                BUTTON_LOGOUT_XPATH
                )
            ).click()

        assert WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(TEXT_USER_NAME_XPATH)) is True
        assert WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(IMAGE_USER_AVATAR_XPATH)) is True
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_LOGIN_AND_REGISTRATION_XPATH))
