import allure

from config import PROFILE_PAGE_URL
from locators.profile_page_locators import ProfilePageLocators
from pages.base_page import BasePage


class ProfilePage(BasePage):

    @allure.step("Дожидаемся загрузки профиля")
    def wait_profile_page_is_loaded(self):
        self.is_element_present(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step("Переходим в историю заказов")
    def open_order_history(self):
        self.click_on_element(ProfilePageLocators.ORDER_HISTORY)

    @allure.step('Вылогиниваемся через кнопку "Выход"')
    def logout(self):
        self.click_on_element(ProfilePageLocators.LOGOUT_BUTTON)

    @allure.step('Проверяем, что url соответствует странице "Личный кабинет"')
    def check_profile_page_url_is_correct(self):
        self.wait_profile_page_is_loaded()
        current_url = self.return_current_url()
        assert current_url == PROFILE_PAGE_URL
