import pytest
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from src.helpers import generate_mail_invalid_mask
from src.locators import *


class TestRegistration:

    def test_registration_successfull_completion(self, driver, generate_login_and_password):

        #Открываем вход и регистрация, открываем форму регистрации
        driver.find_element(*BUTTON_LOGIN_AND_REGISTRATION_XPATH).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                BUTTON_NO_ACCOUNT_XPATH
            )
        ).click()

        #Ждем появления всех полей в форме регистрации
        WebDriverWait(driver, 5).until(
            EC.all_of(
                EC.visibility_of_element_located(INPUT_EMAIL_XPATH),
                EC.visibility_of_element_located(INPUT_PASSWORD_XPATH),
                EC.visibility_of_element_located(INPUT_REPEAT_PASSWORD_XPATH),
            )
        )

        #Генерируем логин, пароль. Вводим значения в поля регистрации и создаем аккаунт
        data_login_password = generate_login_and_password
        driver.find_element(*INPUT_EMAIL_XPATH).send_keys(data_login_password[0])
        driver.find_element(*INPUT_PASSWORD_XPATH).send_keys(data_login_password[1])
        driver.find_element(*INPUT_REPEAT_PASSWORD_XPATH).send_keys(data_login_password[1])
        driver.find_element(*BUTTON_CREATE_ACCOUNT_XPATH).click()

        #Ждем появления раздела с инфо о пользователе
        WebDriverWait(driver, 15).until(
            EC.all_of(
                EC.presence_of_element_located(IMAGE_USER_AVATAR_XPATH),
                EC.presence_of_element_located(TEXT_USER_NAME_XPATH)
            )
        )

        #Проверяем, что у пользователя есть аватар и имя, произошел переход на главную страницу
        assert driver.find_element(*IMAGE_USER_AVATAR_XPATH).get_attribute('xmlns') == 'http://www.w3.org/2000/svg'
        assert driver.find_element(*TEXT_USER_NAME_XPATH).text == 'User.'

    @pytest.mark.parametrize('data_list_mail_password', generate_mail_invalid_mask())
    def test_registration_invalid_mask_email(self, driver, data_list_mail_password):
        #Открываем вход и регистрация, открываем форму регистрации
        driver.find_element(*BUTTON_LOGIN_AND_REGISTRATION_XPATH).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                BUTTON_NO_ACCOUNT_XPATH
                )
            ).click()

        #Ждем появления всех полей в форме регистрации
        WebDriverWait(driver, 5).until(
            EC.all_of(
                EC.visibility_of_element_located(INPUT_EMAIL_XPATH),
                EC.visibility_of_element_located(INPUT_PASSWORD_XPATH),
                EC.visibility_of_element_located(INPUT_REPEAT_PASSWORD_XPATH),
            )
        )

        #Генерируем логин, пароль. Вводим значения в поля регистрации и создаем аккаунт
        data_login_password = data_list_mail_password
        driver.find_element(*INPUT_EMAIL_XPATH).send_keys(data_login_password[0])
        driver.find_element(*INPUT_PASSWORD_XPATH).send_keys(data_login_password[1])
        driver.find_element(*INPUT_REPEAT_PASSWORD_XPATH).send_keys(data_login_password[1])
        driver.find_element(*BUTTON_CREATE_ACCOUNT_XPATH).click()

        #Проверяем, что поля Email, «Пароль», «Повторите пароль» выделены красным, 
        #под полем Email отображается сообщение «Ошибка».
        WebDriverWait(driver, 5).until(
                    EC.all_of(
                        EC.visibility_of_element_located(ERROR_EMAIL_XPATH),
                        EC.visibility_of_element_located(ERROR_PASSWORD_XPATH),
                        EC.visibility_of_element_located(ERROR_SUBMIT_PASSWORD_XPATH),
                        EC.visibility_of_element_located(ERROR_TEXT_UNDER_MAIL),
                    )
                )
        
        assert driver.find_element(*ERROR_EMAIL_XPATH).value_of_css_property('border') == '1px solid rgb(255, 105, 114)'
        assert driver.find_element(*ERROR_PASSWORD_XPATH).value_of_css_property('border') == '1px solid rgb(255, 105, 114)'
        assert driver.find_element(*ERROR_SUBMIT_PASSWORD_XPATH).value_of_css_property('border') == '1px solid rgb(255, 105, 114)'
        assert driver.find_element(*ERROR_TEXT_UNDER_MAIL).text == 'Ошибка'

    def test_registration_excist_user_error(self, driver, create_user_account):
        #Открываем вход и регистрация, открываем форму регистрации
        driver.find_element(*BUTTON_LOGIN_AND_REGISTRATION_XPATH).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                BUTTON_NO_ACCOUNT_XPATH
                )
            ).click()

        #Ждем появления всех полей в форме регистрации
        WebDriverWait(driver, 5).until(
            EC.all_of(
                EC.visibility_of_element_located(INPUT_EMAIL_XPATH),
                EC.visibility_of_element_located(INPUT_PASSWORD_XPATH),
                EC.visibility_of_element_located(INPUT_REPEAT_PASSWORD_XPATH),
            )
        )

        #Вводим значения в поля регистрации и пробуем создать уже зарегистрированный аккаунт
        user_data = create_user_account
        driver.find_element(*INPUT_EMAIL_XPATH).send_keys(user_data[0])
        driver.find_element(*INPUT_PASSWORD_XPATH).send_keys(user_data[1])
        driver.find_element(*INPUT_REPEAT_PASSWORD_XPATH).send_keys(user_data[1])
        driver.find_element(*BUTTON_CREATE_ACCOUNT_XPATH).click()

        #Проверяем, что поля Email, «Пароль», «Повторите пароль» выделены красным, 
        #под полем Email отображается сообщение «Ошибка».
        WebDriverWait(driver, 5).until(
                    EC.all_of(
                        EC.visibility_of_element_located(ERROR_EMAIL_XPATH),
                        EC.visibility_of_element_located(ERROR_PASSWORD_XPATH),
                        EC.visibility_of_element_located(ERROR_SUBMIT_PASSWORD_XPATH),
                        EC.visibility_of_element_located(ERROR_TEXT_UNDER_MAIL),
                    )
                )
        
        assert driver.find_element(*ERROR_EMAIL_XPATH).value_of_css_property('border') == '1px solid rgb(255, 105, 114)'
        assert driver.find_element(*ERROR_PASSWORD_XPATH).value_of_css_property('border') == '1px solid rgb(255, 105, 114)'
        assert driver.find_element(*ERROR_SUBMIT_PASSWORD_XPATH).value_of_css_property('border') == '1px solid rgb(255, 105, 114)'
        assert driver.find_element(*ERROR_TEXT_UNDER_MAIL).text == 'Ошибка'

