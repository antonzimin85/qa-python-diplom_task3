import allure

from config import ORDER_FEED_PAGE_URL
from locators.orders_feed_page_locators import OrdersFeedPageLocators
from pages.base_page import BasePage


class OrdersFeedPage(BasePage):

    @allure.step('Кликаем по заказу в "Ленте заказов"')
    def click_on_the_order(self):
        self.click_on_element(OrdersFeedPageLocators.FIRST_ORDER)

    @allure.step("Получаем количество заказов, выполненных за все время")
    def get_completed_orders_count_all_time(self):
        return int(self.return_element_text(OrdersFeedPageLocators.COMPLETED_ALL_TIME))

    @allure.step("Получаем количество заказов, выполненных за сегодня")
    def get_completed_orders_count_today(self):
        return int(self.return_element_text(OrdersFeedPageLocators.COMPLETED_TODAY))

    @allure.step('Проверяем, что заказ появился в разделе "В работе"')
    def check_order_appears_in_inprogress_section(self, order_id):
        order_locator_by_order_id = self.get_order_locator_by_order_id(
            OrdersFeedPageLocators.ORDER_ID_IN_PROGRESS, order_id
        )
        assert self.check_element_is_visible(order_locator_by_order_id)

    @staticmethod
    def get_order_locator_by_order_id(order_locator, order_id):
        by, locator = order_locator
        return by, locator.format(order_id)

    @allure.step("Проверяем, что заказ отображается в ленте заказов")
    def check_created_order_is_displayed_in_orders_feed(self, order_id):
        order_locator_by_order_id = self.get_order_locator_by_order_id(
            OrdersFeedPageLocators.ORDER_ID, order_id
        )
        assert self.check_element_is_visible(order_locator_by_order_id)

    @allure.step('Проверяем, что url соответствует странице "Лента Заказов"')
    def check_orders_feed_page_url(self):
        current_url = self.return_current_url()
        assert current_url == ORDER_FEED_PAGE_URL

    @allure.step("Проверяем, что количество заказов за все время увеличилось")
    def check_completed_all_time_orders_counter_is_increased(
        self, initial_counter_value
    ):
        current_counter_value = self.get_completed_orders_count_all_time()
        assert current_counter_value > initial_counter_value

    @allure.step("Проверяем, что количество заказов за сегодня увеличилось")
    def check_completed_today_orders_counter_is_increased(self, initial_counter_value):
        current_counter_value = self.get_completed_orders_count_today()
        assert current_counter_value > initial_counter_value

