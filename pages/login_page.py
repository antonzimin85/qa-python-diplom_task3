import allure

from config import LOGIN_PAGE_URL
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Дожидаемся загрузки login страницы")
    def wait_login_page_is_loaded(self):
        self.is_element_present(LoginPageLocators.ENTER_BUTTON)

    @allure.step('Кликаем на ссылку "Восстановить пароль"')
    def click_on_recover_password_link(self):
        self.click_on_element(LoginPageLocators.RECOVER_PASSWORD_LINK)

    @allure.step("Вводим email")
    def enter_email(self, email):
        self.enter_text(LoginPageLocators.EMAIL_FIELD, email)

    @allure.step("Вводим пароль")
    def enter_password(self, password):
        self.enter_text(LoginPageLocators.PASSWORD_FIELD, password)

    @allure.step('Кликаем по кнопке "Войти"')
    def click_on_enter_button(self):
        self.click_on_element(LoginPageLocators.ENTER_BUTTON)

    @allure.step("Проверяем, что url соответствует login странице")
    def check_login_page_url(self):
        self.wait_login_page_is_loaded()
        current_url = self.return_current_url()
        assert current_url == LOGIN_PAGE_URL
