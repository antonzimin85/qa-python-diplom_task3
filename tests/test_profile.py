import allure


class TestProfile:

    @allure.title('Проверка перехода в личный кабинет')
    @allure.description(
        'Проверка, что открывается личный кабинет для авторизованного пользователя'
    )
    def test_open_personal_account_page_page_is_opened(
        self, register_new_user, profile_page
    ):
        profile_page.check_profile_page_url_is_correct()

    @allure.title('Проверка перехода в историю заказов')
    @allure.description('Проверка, что можно перейти в историю заказов')
    def test_open_order_history_order_history_is_opened(
        self, register_new_user, profile_page, order_history
    ):
        profile_page.open_order_history()
        order_history.check_order_page_url_is_correct()

    @allure.title('Проверка выхода из аккаунта')
    @allure.description('Проверка, что можно вылогиниться')
    def test_logout_user_is_logged_out(
        self, register_new_user, login_page, profile_page, header
    ):
        profile_page.logout()
        login_page.check_login_page_url()
