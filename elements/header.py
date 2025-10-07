import allure

from locators.header_locators import HeaderLocators
from pages.base_page import BasePage


class Header(BasePage):

    @allure.step('Кликаем на ссылку "Личный Кабинет"')
    def open_personal_account(self):
        self.click_on_element(HeaderLocators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step('Кликаем на ссылку "Конструктор"')
    def open_constructor(self):
        self.click_on_element(HeaderLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Кликаем на ссылку "Лента Заказов"')
    def open_orders_feed(self):
        self.click_on_element(HeaderLocators.ORDER_FEED_BUTTON)
