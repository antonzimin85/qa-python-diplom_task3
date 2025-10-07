import allure


class TestMainFunctionality:

    @allure.title('Проверка перехода на страницу конструктора')
    @allure.description('Проверка, что можно перейти на страницу конструктора')
    def test_navigate_to_constructor_page_page_is_opened(
        self, login_page, header, constructor_page
    ):
        header.open_constructor()
        constructor_page.check_constructor_page_url()

    @allure.title('Проверка перехода на страницу "Лента Заказов"')
    @allure.description('Проверка, что можно перейти на страницу "Лента Заказов"')
    def test_navigate_to_orders_feed_page(self, main_page, header, orders_feed_page):
        header.open_orders_feed()
        orders_feed_page.check_orders_feed_page_url()

    @allure.title('Проверка клика на ингредиент')
    @allure.description(
        'Проверка, что при клике на ингредиент открывается popup "Детали ингредиента"'
    )
    def test_click_on_ingredient_ingredient_popup_is_opened(
        self, main_page, header, constructor_page, ingredient_popup
    ):
        header.open_constructor()
        constructor_page.click_on_ingredient()
        ingredient_popup.check_ingredient_popup_is_displayed()

    @allure.title('Проверка закрытия popup ингредиента')
    @allure.description('Проверка, что при клике на кнопку закрытия popup закрывается')
    def test_close_ingredient_popup_popup_is_closed(
        self, main_page, header, constructor_page, ingredient_popup
    ):
        header.open_constructor()
        constructor_page.click_on_ingredient()
        ingredient_popup.close_ingredient_popup()
        ingredient_popup.check_ingredient_popup_is_not_displayed()

    @allure.title('Проверка добавления ингредиента')
    @allure.description(
        'Проверка, что при добавлении ингредиента, увеличивается счетчик'
    )
    def test_drag_and_drop_ingredient_counter_decreases(
        self, main_page, header, constructor_page
    ):
        header.open_constructor()
        constructor_page.check_ingredient_counter_increases()

    @allure.title('Проверка оформления заказа')
    @allure.description(
        'Проверка, что авторизованный пользователь может оформить заказ'
    )
    def test_logged_in_user_create_order(
        self,
        register_new_user,
        constructor_page_logged_in_user,
        order_confirmation_popup,
    ):
        constructor_page_logged_in_user.drag_and_drop_ingredient_to_basket()
        constructor_page_logged_in_user.click_on_place_order_button()
        order_confirmation_popup.check_order_confirmation_popup_is_displayed()
