from selenium.webdriver.common.by import By


class OrdersFeedPageLocators:

    FIRST_ORDER = (By.XPATH, './/li[contains(@class, "OrderHistory_listItem")][1]')
    ORDER_ID = (By.XPATH, './/p[text()="#0{}"]')
    ORDERS_ID_LIST = (
        By.XPATH,
        './/div[contains(@class, "OrderHistory_textBox")]/p[contains(@class, "text text_type_digits")]',
    )
    COMPLETED_ALL_TIME = (
        By.XPATH,
        './/p[text()="Выполнено за все время:"]//following-sibling::p[contains(@class, "OrderFeed_number")]',
    )
    COMPLETED_TODAY = (
        By.XPATH,
        './/p[text()="Выполнено за сегодня:"]//following-sibling::p[contains(@class, "OrderFeed_number")]',
    )
    ORDER_ID_IN_PROGRESS = (By.XPATH, '//li[contains(., "{}")]')
