import allure
import requests

import config


class UserApi:

    @staticmethod
    @allure.step("Регистрация нового пользователя")
    def register_new_user(user_data):
        response = requests.post(config.REGISTER_USER_ENDPOINT_URL, json=user_data)
        return response

    @staticmethod
    @allure.step("Удаление пользователя")
    def delete_user(token):
        headers = {"Authorization": token}
        response = requests.delete(config.USER_ENDPOINT_URL, headers=headers)
        return response
