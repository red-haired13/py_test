
import pytest
from pages.login_page import LoginPage, message
from pages.product_page import ProductPage

#Проверка логина(правильный ввод)
@pytest.mark.parametrize("username, password", [
    ("standard_user", "secret_sauce"),
    ("performance_glitch_user", "secret_sauce"),
    ("visual_user", "secret_sauce")
])
def test_auth_correct(browser,username,password):
    login_page = LoginPage(browser)
    login_page.open_demosauce()
    login_page.login_user_name(username)
    login_page.password_user_name(password)
    login_page.button_click()
    product_page = ProductPage(browser)
    product_page.button_menu.is_displayed()

#Проверка логина(неправильный ввод пароля)
def test_auth_incorrect(browser):
    login_page = LoginPage(browser)
    login_page.open_demosauce()
    login_page.login_user_name('standard_user')
    login_page.password_user_name('secret')
    login_page.button_click()
    login_page.read_message()
    assert "Epic sadface: Username and password do not match any user in this service" in login_page.read_message()

#Проверка логина(УЗ заблокирована)
def test_auth_locked(browser):
    login_page = LoginPage(browser)
    login_page.open_demosauce()
    login_page.login_user_name('locked_out_user')
    login_page.password_user_name('secret_sauce')
    login_page.button_click()
    login_page.read_message()
    assert "Epic sadface: Sorry, this user has been locked out." in login_page.read_message()

#Проверка выхода из УЗ
def test_logout(browser):
    login_page = LoginPage(browser)
    login_page.open_demosauce()
    login_page.login_user_name('standard_user')
    login_page.password_user_name('secret_sauce')
    login_page.button_click()
    product_page = ProductPage(browser)
    product_page.button_click()
    product_page.logout_click()
    login_page.username_is_displayed()