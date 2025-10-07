from selenium.webdriver.common.by import By


class ForgotPasswordPageLocators:

    EMAIL_FIELD = (By.XPATH, './/input[@name="name"]')
    RESTORE_BUTTON = (By.XPATH, './/button[text()="Восстановить"]')
    ENTER_PASSWORD_FIELD = (By.XPATH, './/input[@name="Введите новый пароль"]')
    ACTIVE_PASSWORD_FIELD = (
        By.XPATH,
        './/div[contains(@class, "input_status_active")]',
    )
    HIDE_PASSWORD_ELEMENT = (By.XPATH, './/div[contains(@class, "input__icon-action")]')
