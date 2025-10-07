import allure

from locators.ingredient_popup_locators import IngredientPopupLocators
from pages.base_page import BasePage


class IngredientPopup(BasePage):

    @allure.step("Закрываем popup")
    def close_ingredient_popup(self):
        self.click_on_element(IngredientPopupLocators.CLOSE_BUTTON)

    @allure.step('Проверяем, что отображается popup с заголовком "Детали ингредиента"')
    def check_ingredient_popup_is_displayed(self):
        assert self.check_element_is_visible(IngredientPopupLocators.INGREDIENT_TITLE)

    @allure.step(
        'Проверяем, что не отображается popup с заголовком "Детали ингредиента"'
    )
    def check_ingredient_popup_is_not_displayed(self):
        assert self.check_element_is_not_visible(
            IngredientPopupLocators.INGREDIENT_TITLE
        )
