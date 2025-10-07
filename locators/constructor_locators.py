from selenium.webdriver.common.by import By


class ConstructorLocators:

    BEEN_R2D3 = (By.XPATH, './/a[@href="/ingredient/61c0c5a71d1f82001bdaaa6d"]')
    BEEN_R2D3_COUNTER = (
        By.XPATH,
        './/a[@href="/ingredient/61c0c5a71d1f82001bdaaa6d"]//p[contains(@class, "counter_counter__num")]',
    )
    TITLE = (By.XPATH, './/h1[text()="Соберите бургер"]')
    BURGER_CONSTRUCTOR_BASKET = (
        By.XPATH,
        './/ul[contains(@class, "BurgerConstructor_basket")]',
    )
    PLACE_ORDER_BUTTON = (By.XPATH, './/button[text()="Оформить заказ"]')
