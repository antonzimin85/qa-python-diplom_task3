from selenium.webdriver.common.by import By


class OrderConfirmationPopupLocators:

    CONFIRM_ORDER_MESSAGE = (By.XPATH, './/p[text()="Ваш заказ начали готовить"]')
    ORDER_ID = (By.XPATH, './/p[text()="идентификатор заказа"]/preceding-sibling::h2')
    CLOSE_BUTTON = (By.XPATH, './/button[contains(@class, "Modal_modal__close")]')
    SPINNER = (By.XPATH, './/div[contains(@class, "Modal_modal_opened")]')
