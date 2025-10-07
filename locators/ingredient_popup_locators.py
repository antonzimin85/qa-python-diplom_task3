from selenium.webdriver.common.by import By


class IngredientPopupLocators:

    INGREDIENT_TITLE = (By.XPATH, './/h2[text()="Детали ингредиента"]')
    CLOSE_BUTTON = (
        By.XPATH,
        './/section[contains(@class, "Modal_modal_opened")]//button[contains(@class, "Modal_modal__close")]',
    )
