import allure

from locators.order_details_popup_locators import OrderDetailsPopupLocators
from pages.base_page import BasePage


class OrderDetailsPopup(BasePage):

    @allure.step("Проверяем, что popup заказа отображается")
    def check_order_details_popup_is_displayed(self):
        self.check_element_is_visible(OrderDetailsPopupLocators.ORDER_COMPOSITION_TITLE)
