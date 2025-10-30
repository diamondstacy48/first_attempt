# БЫЛО до conftest
# import pytest
# from pages.login_page import LoginPage
# from pages.dashboard_page import DashboardPage
#
#
# @pytest.mark.parametrize('username, password', [
#     ('user', 'user'),
#     ('admin', 'admin')
# ])
# def test_login_success(page, username, password):
#     login_page = LoginPage(page)
#     dashboard_page = DashboardPage(page)
#
#     login_page.navigate()
#     login_page.login(username, password)
#
#     dashboard_page.assert_welcome_message(f"Welcome {username}")
#
#
# def test_login_failure(page):
#     login_page = LoginPage(page)
#     login_page.navigate()
#     login_page.login('invalid_user', 'invalid_password')
#     assert login_page.get_error_message() == 'Invalid credentials. Please try again.'

# СТАЛО
# project/tests/test_login.py
# import pytest
#
#
# def test_login_failure(login_page):
#     login_page.navigate()
#     login_page.login('user', 'password')
#
#     assert login_page.get_error_message() == 'Invalid credentials. Please try again.'
#
#
# @pytest.mark.parametrize('username, password', [
#     ('user', 'user'),
#     ('admin', 'admin')
# ])
# def test_login_success(login_page, dashboard_page, username, password):
#     login_page.navigate()
#     login_page.login(username,password)
#     dashboard_page.assert_welcome_message(f"Welcome {username}")

import pytest
import allure


@allure.feature('Авторизация')
@allure.story('Авторизация недействительные учетные данные')
@allure.severity(allure.severity_level.CRITICAL)
@allure.title('Авторизаиция с недействительными учетными данными')
def test_login_failure(login_page):
    with allure.step('Открыть страницу авторизации'):
        login_page.navigate()
    with allure.step('Ввести в форму авторизации недействительные учетные данные'):
        login_page.login('invalid_user', 'invalid_password')
    with allure.step('Отображается ошибка - Invalid credentials. Please try again.'):
        assert login_page.get_error_message() == 'Invalid credentials. Please try again.'


@allure.feature('Login')
@allure.story('Login with valid credentials')
@allure.severity(allure.severity_level.CRITICAL)
@allure.title('Авторизаиця с корректными учетными данными')
@pytest.mark.parametrize('username, password', [
    ('user', 'user'),
    ('admin', 'admin')
])
def test_login_success(login_page, dashboard_page, username, password):
    with allure.step('Открыть страницу авторизации'):
        login_page.navigate()
    with allure.step('Ввести в форму авторизации недействительные учетные данные'):
        login_page.login(username, password)
    with allure.step('Отображается приветственное сообщение с именем пользователя'):
        dashboard_page.assert_welcome_message(f"Welcome {username}")

# генерация отчета с путем к папке allure generate \projectname\reports --clean
# или allure serve reports (не надо генерировать репортс заранее)
