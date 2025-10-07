import allure
import requests

from config import ALL_ORDERS_ENDPOINT_URL


class OrdersApi:

    @staticmethod
    @allure.step("Получение выполненных заказов за все время")
    def get_completed_orders_all_time():
        response = requests.get(ALL_ORDERS_ENDPOINT_URL)
        return response.json()["total"]

    @staticmethod
    @allure.step("Получение выполненных заказов сегодня")
    def get_completed_orders_today():
        response = requests.get(ALL_ORDERS_ENDPOINT_URL)
        return response.json()["totalToday"]
