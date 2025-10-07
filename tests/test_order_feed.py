import allure


class TestOrderFeed:

    @allure.title('Проверка всплывающего окна с деталями заказа')
    @allure.description(
        'Проверка, что при клике на заказ в ленте, открывается popup с деталями заказа'
    )
    def test_order_details_popup_pop_is_displayed(
        self, main_page, header, orders_feed_page, order_details_popup
    ):
        header.open_orders_feed()
        orders_feed_page.click_on_the_order()
        order_details_popup.check_order_details_popup_is_displayed()

    @allure.title('Проверка заказов пользователя в ленте заказов')
    @allure.description(
        'Проверка, что заказы авторизованного пользователя отображаются в ленте заказов'
    )
    def test_created_order_is_displayed_in_orders_feed(
        self, register_new_user, create_order_and_return_order_id, orders_feed_page
    ):
        created_order_id = create_order_and_return_order_id
        orders_feed_page.check_created_order_is_displayed_in_orders_feed(
            created_order_id
        )

    @allure.title('Проверка количества выполненных заказов за все время')
    @allure.description(
        'Проверка, что после создания заказа, количество выполненных заказов за все время увеличилось'
    )
    def test_completed_all_time_orders_counter_is_increased(
        self,
        completed_orders_all_time_count,
        register_new_user,
        create_order_and_return_order_id,
        orders_feed_page,
    ):
        current_value_completed_all_time_orders = completed_orders_all_time_count
        orders_feed_page.check_completed_all_time_orders_counter_is_increased(
            current_value_completed_all_time_orders
        )

    @allure.title('Проверка количества выполненных заказов за сегодня')
    @allure.description(
        'Проверка, что после создания заказа, количество выполненных заказов за сегодня увеличилось'
    )
    def test_completed_today_orders_counter_is_increased(
        self,
        completed_orders_today_count,
        register_new_user,
        create_order_and_return_order_id,
        orders_feed_page,
    ):
        current_value_completed_today_orders = completed_orders_today_count
        orders_feed_page.check_completed_today_orders_counter_is_increased(
            current_value_completed_today_orders
        )

    @allure.title('Проверка раздела "В работе"')
    @allure.description(
        'Проверка, что созданный заказ отображается в разделе "В работе"'
    )
    def test_created_order_is_displayed_in_inprogress_section(
        self, register_new_user, create_order_and_return_order_id, orders_feed_page
    ):
        created_order_id = create_order_and_return_order_id
        orders_feed_page.check_order_appears_in_inprogress_section(created_order_id)
