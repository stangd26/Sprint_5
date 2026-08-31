from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import BASE_URL

from locators import (
    NAME_INPUT,
    REGISTER_EMAIL_INPUT,
    REGISTER_PASSWORD_INPUT,
    REGISTER_BUTTON,
    PERSONAL_ACCOUNT_BUTTON,
    CONSTRUCTOR_BUTTON,
    STELLAR_BURGERS_LOGO,
    LOGOUT_BUTTON,
    LOGIN_EMAIL_INPUT,
    LOGIN_PASSWORD_INPUT,
    LOGIN_BUTTON,
)


# Регистрация пользователя
def register_user(driver, user):
    
    driver.get(f"{BASE_URL}/register")

    driver.find_element(*NAME_INPUT).send_keys(
        user["name"]
    )

    driver.find_element(*REGISTER_EMAIL_INPUT).send_keys(
        user["email"]
    )

    driver.find_element(*REGISTER_PASSWORD_INPUT).send_keys(
        user["password"]
    )

    driver.find_element(*REGISTER_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.url_contains("/login")
    )

# Вход
def login(driver, user):
    
    driver.find_element(*LOGIN_EMAIL_INPUT).send_keys(
        user["email"]
    )

    driver.find_element(*LOGIN_PASSWORD_INPUT).send_keys(
        user["password"]
    )

    driver.find_element(*LOGIN_BUTTON).click()

    WebDriverWait(driver, 10).until(
        EC.url_to_be(f"{BASE_URL}/")
    )


class TestAccount:

    # Тест перехода в личный кабинет
    def test_go_to_personal_account(self, registered_user):
        
        driver = webdriver.Chrome()

        register_user(driver, registered_user)

        login(driver, registered_user)

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/account")
        )

        assert "/account" in driver.current_url

        driver.quit()

    # Тест перехода из ЛК в конструктор
    def test_go_from_account_to_constructor(self, registered_user):
        
        driver = webdriver.Chrome()

        register_user(driver, registered_user)

        login(driver, registered_user)

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/account")
        )

        driver.find_element(*CONSTRUCTOR_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be(f"{BASE_URL}/")
        )

        assert driver.current_url == f"{BASE_URL}/"

        driver.quit()

    # Тест перехода в конструктор через лого
    def test_go_from_account_to_constructor_by_logo(self, registered_user):
        
        driver = webdriver.Chrome()

        register_user(driver, registered_user)

        login(driver, registered_user)

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/account")
        )

        driver.find_element(*STELLAR_BURGERS_LOGO).click()

        WebDriverWait(driver, 10).until(
            EC.url_to_be(f"{BASE_URL}/")
        )

        assert driver.current_url == f"{BASE_URL}/"

        driver.quit()

    # Тест выхода из аккаунта
    def test_logout(self, registered_user):
        
        driver = webdriver.Chrome()

        register_user(driver, registered_user)

        login(driver, registered_user)

        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()

        wait = WebDriverWait(driver, 10)

        wait.until(
            EC.url_contains("/account")
        )

        wait.until(
            EC.element_to_be_clickable(LOGOUT_BUTTON)
        ).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        assert "/login" in driver.current_url

        driver.quit()
