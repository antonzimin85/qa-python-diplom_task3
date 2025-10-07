import allure

from config import BASE_URL
from locators.constructor_locators import ConstructorLocators
from pages.base_page import BasePage


class ConstructorPage(BasePage):

    @allure.step("Кликаем на ингредиент")
    def click_on_ingredient(self):
        self.click_on_element(ConstructorLocators.BEEN_R2D3)

    @allure.step("Значение счетчика ингредиента")
    def counter_value(self):
        counter_value = int(
            self.return_element_text(ConstructorLocators.BEEN_R2D3_COUNTER)
        )
        return counter_value

    @allure.step("Перетаскиваем ингредиент в корзину")
    def drag_and_drop_ingredient_to_basket(self):
        self.drag_and_drop_element(
            ConstructorLocators.BEEN_R2D3, ConstructorLocators.BURGER_CONSTRUCTOR_BASKET
        )

    @allure.step('Кликаем на кнопку "Оформить заказ"')
    def click_on_place_order_button(self):
        self.click_on_element(ConstructorLocators.PLACE_ORDER_BUTTON)

    @allure.step("Проверяем, что счетчик увеличился")
    def check_ingredient_counter_increases(self):
        initial_counter_value = self.counter_value()
        self.drag_and_drop_ingredient_to_basket()
        changed_counter_value = self.counter_value()
        assert initial_counter_value == changed_counter_value - 2

    @allure.step('Проверяем, что url соответствует странице "Конструктор"')
    def check_constructor_page_url(self):
        current_url = self.return_current_url()
        assert current_url == BASE_URL
