import allure

from config import BASE_URL
from pages.base_page import BasePage


class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Открываем главную страницу")
    def open_page(self):
        self.open_url(BASE_URL)
