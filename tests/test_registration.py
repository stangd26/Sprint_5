from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import BASE_URL

from locators import (
    NAME_INPUT,
    REGISTER_EMAIL_INPUT,
    REGISTER_PASSWORD_INPUT,
    REGISTER_BUTTON,
    PASSWORD_ERROR,
)


class TestRegistration:

    # Тест успешкой регистрации
    def test_successful_registration(self, registered_user):
        
        driver = webdriver.Chrome()

        driver.get(f"{BASE_URL}/register")

        driver.find_element(*NAME_INPUT).send_keys(
            registered_user["name"]
        )

        driver.find_element(*REGISTER_EMAIL_INPUT).send_keys(
            registered_user["email"]
        )

        driver.find_element(*REGISTER_PASSWORD_INPUT).send_keys(
            registered_user["password"]
        )

        driver.find_element(*REGISTER_BUTTON).click()

        WebDriverWait(driver, 10).until(
            EC.url_contains("/login")
        )

        assert "/login" in driver.current_url

        driver.quit()

    # Тест регистрации с некорректным паролем
    def test_registration_with_invalid_password(self, registered_user):
        
        driver = webdriver.Chrome()

        driver.get(f"{BASE_URL}/register")

        driver.find_element(*NAME_INPUT).send_keys(
            registered_user["name"]
        )

        driver.find_element(*REGISTER_EMAIL_INPUT).send_keys(
            registered_user["email"]
        )

        driver.find_element(*REGISTER_PASSWORD_INPUT).send_keys(
            "12345"
        )

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(REGISTER_BUTTON)
        ).click()

        error = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(PASSWORD_ERROR)
        )

        assert error.is_displayed()
        assert "Некорректный пароль" in error.text

        driver.quit()
