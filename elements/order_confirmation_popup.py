import allure

from locators.order_confirmation_popup_locators import OrderConfirmationPopupLocators
from pages.base_page import BasePage


class OrderConfirmationPopup(BasePage):

    @allure.step("Номер заказа")
    def get_order_id(self):
        self.wait_spinner_disappear()
        order_id = self.return_element_text(OrderConfirmationPopupLocators.ORDER_ID)
        return order_id

    @allure.step("Ждем пока пропадет спиннер")
    def wait_spinner_disappear(self):
        self.wait_element_disappear(OrderConfirmationPopupLocators.SPINNER)

    @allure.step("Закрываем popup с подтверждением заказа")
    def close_order_confirmation_popup(self):
        self.wait_spinner_disappear()
        self.click_on_element(OrderConfirmationPopupLocators.CLOSE_BUTTON)

    @allure.step("Проверяем, что отображается popup c подтверждением заказа")
    def check_order_confirmation_popup_is_displayed(self):
        assert self.check_element_is_visible(
            OrderConfirmationPopupLocators.CONFIRM_ORDER_MESSAGE
        )
