import allure


class TestForgotPassword:

    @allure.title("Проверка перехода на страницу восстановления пароля")
    @allure.description(
        'Проверка, что при клике на кнопку "Восстановить пароль" открывается страница восстановления пароля'
    )
    def test_navigate_to_forgot_password_page_from_login_page_forgot_password_page_is_opened(
        self, forgot_password_page
    ):
        forgot_password_page.check_current_url_is_correct()

    @allure.title('Проверка ввода email и клика по кнопе "Восстановить"')
    @allure.description(
        'Проверка ввода email для восстановления пароля и клика по кнопке "Восстановить"'
    )
    def test_enter_email_and_click_on_restore_button_confirmation_page_is_opened(
        self, forgot_password_page, user_email
    ):
        forgot_password_page.enter_email(user_email)
        forgot_password_page.click_on_recover_button()
        forgot_password_page.check_enter_password_input_is_displayed()

    @allure.title("Проверка активности поля ввода пароля")
    @allure.description(
        "Проверка, что при нажатии на скрывающий элемент поле ввода пароля становится активным"
    )
    def test_enter_password_field_is_active_after_click_on_hide_element(
        self, forgot_password_page, user_email
    ):
        forgot_password_page.enter_email(user_email)
        forgot_password_page.click_on_recover_button()
        forgot_password_page.click_on_password_visibility_element()
        forgot_password_page.check_entered_password_field_is_active()
