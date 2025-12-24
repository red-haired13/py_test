from pages.base_page import BasePage
from selenium.webdriver.common.by import By

#app_logo = (By.CLASS_NAME, '.app_logo')
button_menu = (By.ID, 'react-burger-menu-btn')
logout = (By.ID,'logout_sidebar_link')

class ProductPage(BasePage):
    def __init__(self,browser):
        super().__init__(browser)


    @property
    def button_menu(self):
        return self.find(button_menu)

    @property
    def logout(self):
        return self.find(logout)

    def button_click(self):
        self.button_menu.click()

    def logout_click(self):
        self.logout.click()