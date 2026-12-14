from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.locators import *

class TestRegistration:

    def test_login_exist_user(self, driver, create_user_account):
        wait = WebDriverWait(driver, 10)
        wait.until(EC.element_to_be_clickable(BUTTON_LOGIN_AND_REGISTRATION_XPATH)).click()

        email, password = create_user_account
        wait.until(EC.visibility_of_element_located(INPUT_EMAIL_XPATH)).send_keys(email)
        wait.until(EC.visibility_of_element_located(INPUT_PASSWORD_XPATH)).send_keys(password)
        wait.until(EC.element_to_be_clickable(BUTTON_LOGIN_XPATH)).click()

        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(IMAGE_USER_AVATAR_XPATH))
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(TEXT_USER_NAME_XPATH)).text == 'User.'

    def test_logout_exist_user(self, driver, login_to_created_account):
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable(BUTTON_LOGOUT_XPATH)).click()

        assert WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(TEXT_USER_NAME_XPATH)) is True
        assert WebDriverWait(driver, 10).until(EC.invisibility_of_element_located(IMAGE_USER_AVATAR_XPATH)) is True
        assert WebDriverWait(driver, 10).until(EC.visibility_of_element_located(BUTTON_LOGIN_AND_REGISTRATION_XPATH))
