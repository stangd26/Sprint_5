import pytest

from generators import generate_user

# Генерация данных нового пользователя
@pytest.fixture
def registered_user():
    return generate_user()
