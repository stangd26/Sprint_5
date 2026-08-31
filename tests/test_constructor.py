from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import BASE_URL

from locators import (
    BUNS_TAB,
    SAUCES_TAB,
    FILLINGS_TAB,
)


class TestConstructor:

    # Тест перехода к разделу Булки
    def test_buns_section():
        
        driver = webdriver.Chrome()

        driver.get(BASE_URL)

        buns = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(BUNS_TAB)
        )

        assert "tab_tab_type_current" in buns.get_attribute("class")

        driver.quit()

    # Тест перехода к разделу Соусы
    def test_sauces_section():
        
        driver = webdriver.Chrome()

        driver.get(BASE_URL)

        sauces = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(SAUCES_TAB)
        )

        sauces.click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(SAUCES_TAB)
        )

        assert "tab_tab_type_current" in sauces.get_attribute("class")

        driver.quit()

    # Тест перехода к разделу Начинки
    def test_fillings_section():
        
        driver = webdriver.Chrome()

        driver.get(BASE_URL)

        fillings = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable(FILLINGS_TAB)
        )

        fillings.click()

        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located(FILLINGS_TAB)
        )

        assert "tab_tab_type_current" in fillings.get_attribute("class")

        driver.quit()
