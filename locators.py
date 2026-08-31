# Главная страница

# Кнопка «Войти в аккаунт»
LOGIN_ACCOUNT_BUTTON = (
    "xpath",
    "//button[contains(., 'Войти в аккаунт')]"
)  

# Кнопка «Личный кабинет»
PERSONAL_ACCOUNT_BUTTON = (
    "xpath",
    "//a[contains(@href, '/account')]"
)  

# Кнопка «Конструктор»
CONSTRUCTOR_BUTTON = (
    "xpath",
    "//p[contains(@class, 'AppHeader_header__linkText') and normalize-space()='Конструктор']"
)  

# Логотип Stellar Burgers
STELLAR_BURGERS_LOGO = (
    "xpath",
    "//header//a[@href='/']"
)  


# Регистрация

# Поле «Имя»
NAME_INPUT = (
    "xpath",
    "(//input[@name='name'])[1]"
)  

# Поле «Email»
REGISTER_EMAIL_INPUT = (
    "xpath",
    "(//input[@name='name'])[2]"
)  

# Поле «Пароль»
REGISTER_PASSWORD_INPUT = (
    "xpath",
    "//input[@name='Пароль']"
)  

# Кнопка «Зарегистрироваться»
REGISTER_BUTTON = (
    "xpath",
    "//button[contains(., 'Зарегистрироваться')]"
)  

# Кнопка «Войти» в форме регистрации
LOGIN_FROM_REGISTER_BUTTON = (
    "xpath",
    "//a[contains(., 'Войти')]"
)  

# Сообщение «Некорректный пароль»
PASSWORD_ERROR = (
    "xpath",
    "//*[contains(text(), 'Некорректный пароль')]"
)  

# Восстановление пароля

# Кнопка «Войти» в форме восстановления пароля
LOGIN_FROM_FORGOT_BUTTON = (
    "xpath",
    "//a[contains(., 'Войти')]"
)  

# Авторизация

# Заголовок формы «Вход»
LOGIN_TITLE = (
    "xpath",
    "//h2[normalize-space()='Вход']"
)  

# Поле «Email» на странице входа
LOGIN_EMAIL_INPUT = (
    "xpath",
    "//h2[normalize-space()='Вход']/following::input[@type='text' and @name='name'][1]"
)  

# Поле «Пароль» на странице входа
LOGIN_PASSWORD_INPUT = (
    "xpath",
    "//h2[normalize-space()='Вход']/following::input[@type='password' and @name='Пароль'][1]"
)  

# Кнопка «Войти»
LOGIN_BUTTON = (
    "xpath",
    "//h2[normalize-space()='Вход']/following::button[normalize-space()='Войти'][1]"
)  

# Кнопка «Зарегистрироваться» на странице входа
REGISTER_FROM_LOGIN_BUTTON = (
    "xpath",
    "//a[contains(., 'Зарегистрироваться')]"
)  

# Кнопка «Восстановить пароль»
FORGOT_PASSWORD_BUTTON = (
    "xpath",
    "//a[contains(., 'Восстановить пароль')]"
)  

# Личный кабинет

# Кнопка логаута в профиле
LOGOUT_BUTTON = (
    "xpath",
    "//button[@type='button' and normalize-space()='Выход']"
)


# Конструктор

# Кнопка раздела «Булки»
BUNS_TAB = (
    "xpath",
    "//span[contains(text(), 'Булки')]/.."
)  

# Кнопка раздела «Соусы»
SAUCES_TAB = (
    "xpath",
    "//span[contains(text(), 'Соусы')]/.."
)  

# Кнопка раздела «Начинки»
FILLINGS_TAB = (
    "xpath",
    "//span[contains(text(), 'Начинки')]/.."
)  
