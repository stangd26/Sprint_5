import pytest
from selenium import webdriver
from generators import generate_user

# Создаёт и закрывает драйвер
@pytest.fixture 
def driver(): 
    driver = webdriver.Chrome() 
    yield driver 
    driver.quit()

# Генерация данных нового пользователя
@pytest.fixture
def registered_user():
    return generate_user()
