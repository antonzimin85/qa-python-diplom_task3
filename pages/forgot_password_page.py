import allure

from config import FORGOT_PASSWORD_PAGE_URL
from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Вводим email в поле")
    def enter_email(self, email):
        self.enter_text(ForgotPasswordPageLocators.EMAIL_FIELD, email)

    @allure.step('Кликаем по кнопке "Восстановить"')
    def click_on_recover_button(self):
        self.click_on_element(ForgotPasswordPageLocators.RESTORE_BUTTON)

    @allure.step("Кликаем на кнопку видимости видимости введенного пароля")
    def click_on_password_visibility_element(self):
        self.click_on_element(ForgotPasswordPageLocators.HIDE_PASSWORD_ELEMENT)

    @allure.step("Проверяем, что поле для ввода нового пароля отображается на странице")
    def check_enter_password_input_is_displayed(self):
        assert self.is_element_present(ForgotPasswordPageLocators.ENTER_PASSWORD_FIELD)

    @allure.step('Проверяем, что url соответствует странице "Восстановление пароля"')
    def check_current_url_is_correct(self):
        current_url = self.return_current_url()
        assert current_url == FORGOT_PASSWORD_PAGE_URL

    @allure.step("Проверяем, что введенный пароль виден")
    def check_entered_password_field_is_active(self):
        assert self.is_element_present(ForgotPasswordPageLocators.ACTIVE_PASSWORD_FIELD)
