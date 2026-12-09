import random

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from faker import Faker

from src.helpers import keep_digits
from src.locators import *

class TestCreateAdvertisement:

    def test_create_advertisement_not_auth_user(self, driver):
        driver.find_element(By.XPATH, BUTTON_CREATE_ADVERTISEMENT_XPATH).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                (By.XPATH, WINDOW_AD_WITHOUD_LOGIN_XPATH)
            )
        ).click()

        assert driver.find_element(By.XPATH, WINDOW_AD_WITHOUD_LOGIN_XPATH).text == 'Чтобы разместить объявление, авторизуйтесь'

    def test_create_advertisement_auth_user(self, driver, login_to_created_account):
        faker = Faker('ru_RU')

        #Открываем страницу с созданием карточки товара
        driver.find_element(By.XPATH, BUTTON_CREATE_ADVERTISEMENT_XPATH).click()

        #Заполняем поля название,описание и цена
        name = faker.word()
        description = faker.sentence()
        price = random.randint(1, 1000000)

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                (By.XPATH, INPUT_NAME_PRODUCT_XPATH)
            )
        ).send_keys(f'{name}')        
        driver.find_element(By.XPATH, INPUT_DESCRIPTION_PRODUCT_XPATH).send_keys(f'{description}')
        driver.find_element(By.XPATH, INPUT_PRICE_PRODUCT_XPATH).send_keys(f'{price}')

        #Выбираем состояние товара
        random.choice(driver.find_elements(By.XPATH, RADIOBUTTONS_QUALITY_XPATH)).click()

        #Выбираем город
        driver.find_element(By.XPATH, BUTTON_OPEN_DROPDOWN_MENU_CITY_XPATH).click()
        city = random.choice(WebDriverWait(driver, 5).until(
            EC.visibility_of_all_elements_located(
                (By.XPATH, BUTTONS_DROPDOWN_MENU_CITY_XPATH)
            )
        ))
        city_text = city.text
        city.click()

        #Выбираем категорию товара
        driver.find_element(By.XPATH, BUTTON_OPEN_DROPDOWN_MENU_CATEGORY_XPATH).click()
        category = random.choice(WebDriverWait(driver, 5).until(
                    EC.visibility_of_all_elements_located(
                        (By.XPATH, BUTTONS_DROPDOWN_MENU_CATEGORY_XPATH)
                    )
                ))
        category.click()

        #Сохраняем товар
        driver.find_element(By.XPATH, BUTTON_SUBMIT_PRODUCT_XPATH).click()
        
        #Переходим на страницу пользователя и проверяем созданное объявление
        WebDriverWait(driver, 10).until(EC.url_to_be("https://qa-desk.education-services.ru/"))
        driver.find_element(By.XPATH, BUTTON_OPEN_PROFILE_XPATH).click()

        card_element = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(
                (By.XPATH, CARD_SELF_PRODUCT_XPATH)
            )
        )
        card_text = card_element.text

        assert name in card_text
        assert str(price) in keep_digits(card_text)
        assert city_text in card_text
