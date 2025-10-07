from selenium.webdriver.common.by import By


class LoginPageLocators:

    EMAIL_FIELD = (By.XPATH, './/input[@name="name"]')
    PASSWORD_FIELD = (By.XPATH, './/input[@name="Пароль"]')
    ENTER_BUTTON = (By.XPATH, './/button[text()="Войти"]')
    RECOVER_PASSWORD_LINK = (By.XPATH, './/a[text()="Восстановить пароль"]')
