import allure

from config import ORDER_HISTORY_PAGE_URL
from pages.base_page import BasePage


class OrderHistoryPage(BasePage):

    @allure.step('Проверяем, что url соответствует странице "История заказов"')
    def check_order_page_url_is_correct(self):
        current_url = self.return_current_url()
        assert current_url == ORDER_HISTORY_PAGE_URL
