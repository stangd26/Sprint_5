from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import BASE_URL

from locators import (
    NAME_INPUT,
    REGISTER_EMAIL_INPUT,
    REGISTER_PASSWORD_INPUT,
    REGISTER_BUTTON,
    LOGIN_EMAIL_INPUT,
    LOGIN_PASSWORD_INPUT,
    LOGIN_BUTTON,
    LOGIN_ACCOUNT_BUTTON,
    PERSONAL_ACCOUNT_BUTTON,
    LOGIN_FROM_REGISTER_BUTTON,
    LOGIN_FROM_FORGOT_BUTTON,
)


# Регистрация пользователя
def register_user(driver, user):
    
    driver.get(f"{BASE_URL}/register")

    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.visibility_of_element_located(NAME_INPUT)
    ).send_keys(user["name"])

    wait.until(
        EC.visibility_of_element_located(REGISTER_EMAIL_INPUT)
    ).send_keys(user["email"])

    wait.until(
        EC.visibility_of_element_located(REGISTER_PASSWORD_INPUT)
    ).send_keys(user["password"])

    wait.until(
        EC.element_to_be_clickable(REGISTER_BUTTON)
    ).click()

    wait.until(
        EC.url_contains("/login")
    )

# Логин
def login(driver, user):
    
    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.visibility_of_element_located(LOGIN_EMAIL_INPUT)
    ).send_keys(user["email"])

    wait.until(
        EC.visibility_of_element_located(LOGIN_PASSWORD_INPUT)
    ).send_keys(user["password"])

    wait.until(
        EC.element_to_be_clickable(LOGIN_BUTTON)
    ).click()

    wait.until(
        lambda driver: "/login" not in driver.current_url
    )


class TestLogin:

    # Логин через кнопку Войти в аккаунт на главной странице
    def test_login_from_main_page(self, registered_user):
        
        driver = webdriver.Chrome()

        try:
            register_user(driver, registered_user)

            driver.get(BASE_URL)

            wait = WebDriverWait(driver, 10)

            wait.until(
                EC.element_to_be_clickable(LOGIN_ACCOUNT_BUTTON)
            ).click()

            wait.until(
                EC.url_contains("/login")
            )

            login(driver, registered_user)

            assert "/login" not in driver.current_url

        finally:
            driver.quit()

    # Логин через кнопку Личный кабинет
    def test_login_from_personal_account(self, registered_user):
        
        driver = webdriver.Chrome()

        try:
            register_user(driver, registered_user)

            driver.get(BASE_URL)

            wait = WebDriverWait(driver, 10)

            wait.until(
                EC.element_to_be_clickable(PERSONAL_ACCOUNT_BUTTON)
            ).click()

            wait.until(
                EC.url_contains("/login")
            )

            login(driver, registered_user)

            assert "/login" not in driver.current_url

        finally:
            driver.quit()

    # Логин через кнопку Войти в форме регистрации
    def test_login_from_registration(self, registered_user):
        
        driver = webdriver.Chrome()

        try:
            register_user(driver, registered_user)

            driver.get(f"{BASE_URL}/register")

            wait = WebDriverWait(driver, 10)

            wait.until(
                EC.element_to_be_clickable(LOGIN_FROM_REGISTER_BUTTON)
            ).click()

            wait.until(
                EC.url_contains("/login")
            )

            login(driver, registered_user)

            assert "/login" not in driver.current_url

        finally:
            driver.quit()

    # Логин через кнопку Войти в форме восстановления пароля
    def test_login_from_password_recovery(self, registered_user):
        
        driver = webdriver.Chrome()

        try:
            register_user(driver, registered_user)

            driver.get(f"{BASE_URL}/forgot-password")

            wait = WebDriverWait(driver, 10)

            wait.until(
                EC.element_to_be_clickable(LOGIN_FROM_FORGOT_BUTTON)
            ).click()

            wait.until(
                EC.url_contains("/login")
            )

            login(driver, registered_user)

            assert "/login" not in driver.current_url

        finally:
            driver.quit()
