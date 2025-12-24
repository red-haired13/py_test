from typing import Any

from pytest_check import check

from pages.base_page import BasePage
from selenium.webdriver.common.by import By


button_login = (By.ID,'login-button')
user_name = (By.ID,'user-name')
password_login = (By.ID, 'password')
message = (By.ID, 'login_button_container')

class LoginPage(BasePage):
    def __init__(self,browser):
        super().__init__(browser)

    def open_demosauce(self):
        self.browser.get('https://www.saucedemo.com/')

    @property
    def button_login(self):
        return self.find(button_login)
    @property
    def user_name(self):
        return self.find(user_name)

    @property
    def password(self):
        return self.find(password_login)

    @property
    def message(self):
        return self.find(message)

    def button_click(self):
        self.button_login.click()

    def login_user_name(self,username):
        self.user_name.clear()
        return self.user_name.send_keys(username)

    def password_user_name(self,password):
        self.password.clear()
        return self.password.send_keys(password)

    def read_message(self) -> Any:
        return self.message.text

    def username_is_displayed(self):
        self.user_name.is_displayed()











