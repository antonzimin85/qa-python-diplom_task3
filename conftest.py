import pytest
from faker import Faker
from pygments.lexer import default
from selenium import webdriver

from api.orders_api import OrdersApi
from api.user_api import UserApi
from config import BASE_URL
from elements.header import Header
from elements.ingredient_popup import IngredientPopup
from elements.order_confirmation_popup import OrderConfirmationPopup
from elements.order_details_popup import OrderDetailsPopup
from pages.constructor_page import ConstructorPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.order_history_page import OrderHistoryPage
from pages.orders_feed_page import OrdersFeedPage
from pages.profile_page import ProfilePage

def pytest_addoption(parser):
    parser.addoption('--browser', action='store', default='chrome', help='Browser to run tests: chrome or firefox')


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption('--browser')
    if browser == 'chrome':
        driver = webdriver.Chrome()
    elif browser == 'firefox':
        driver = webdriver.Firefox()

    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def header(driver):
    header = Header(driver)
    return header


@pytest.fixture(scope="function")
def ingredient_popup(driver):
    ingredient_popup = IngredientPopup(driver)
    return ingredient_popup


@pytest.fixture(scope="function")
def order_confirmation_popup(driver):
    order_confirmation_popup = OrderConfirmationPopup(driver)
    return order_confirmation_popup


@pytest.fixture(scope="function")
def order_details_popup(driver):
    order_details_popup = OrderDetailsPopup(driver)
    return order_details_popup


@pytest.fixture(scope="function")
def main_page(driver):
    main_page = MainPage(driver)
    main_page.open_url(BASE_URL)
    return main_page


@pytest.fixture(scope="function")
def login_page(driver, main_page, header):
    header.open_personal_account()
    login_page = LoginPage(driver)
    return login_page


@pytest.fixture(scope="function")
def constructor_page(driver):
    constructor_page = ConstructorPage(driver)
    return constructor_page


@pytest.fixture(scope="function")
def constructor_page_logged_in_user(driver, user_data, main_page, login_page, header):
    login_page.enter_email(user_data["email"])
    login_page.enter_password(user_data["password"])
    login_page.click_on_enter_button()
    header.open_constructor()
    constructor_page = ConstructorPage(driver)
    return constructor_page


@pytest.fixture(scope="function")
def orders_feed_page(driver):
    orders_feed_page = OrdersFeedPage(driver)
    return orders_feed_page


@pytest.fixture(scope="function")
def profile_page(driver, user_data, main_page, login_page, header):
    login_page.enter_email(user_data["email"])
    login_page.enter_password(user_data["password"])
    login_page.click_on_enter_button()
    header.open_personal_account()
    profile_page = ProfilePage(driver)
    return profile_page


@pytest.fixture(scope="function")
def order_history(driver):
    order_history = OrderHistoryPage(driver)
    return order_history


@pytest.fixture(scope="function")
def forgot_password_page(driver, main_page, login_page):
    login_page.click_on_recover_password_link()
    forgot_password_page = ForgotPasswordPage(driver)
    return forgot_password_page


@pytest.fixture(scope="function")
def create_order_and_return_order_id(
    driver, constructor_page_logged_in_user, header, order_confirmation_popup
):
    constructor_page_logged_in_user.drag_and_drop_ingredient_to_basket()
    constructor_page_logged_in_user.click_on_place_order_button()
    order_confirmation_popup.wait_spinner_disappear()
    order_id = order_confirmation_popup.get_order_id()
    order_confirmation_popup.close_order_confirmation_popup()
    header.open_orders_feed()
    return order_id


@pytest.fixture(scope="function")
def completed_orders_all_time_count():
    return OrdersApi.get_completed_orders_all_time()


@pytest.fixture(scope="function")
def completed_orders_today_count():
    return OrdersApi.get_completed_orders_today()


@pytest.fixture(scope="function")
def user_email():
    faker = Faker()
    email = faker.safe_email()
    return email


@pytest.fixture(scope="function")
def user_data():
    faker = Faker()
    user_email = faker.safe_email()
    password = faker.password(
        length=7, special_chars=False, upper_case=False, digits=False
    )
    user_name = faker.name()
    user_data = {
        "email": f"{user_email}tstzim",
        "password": f"{password}",
        "name": f"{user_name}",
    }
    return user_data


@pytest.fixture(scope="function")
def register_new_user(user_data):
    register_response = UserApi.register_new_user(user_data)
    token = register_response.json()["accessToken"]
    yield register_response
    UserApi.delete_user(token)
