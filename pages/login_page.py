from pages.base_page import BasePage
from locators.login_page_locators import LoginPage as l
from data import Data as d
import allure


class LoginPage(BasePage):

    @allure.step("Ввести email")
    def send_email(self):
        self.wait_visible(l.EMAIL_INPUT).send_keys(d.EMAIL)

    @allure.step("Ввести пароль")
    def send_password(self):
        self.wait_visible(l.PASSWORD_INPUT).send_keys(d.PASSWORD)
    
    @allure.step("Нажать на кнопку Войти")
    def click_login_button(self):
        self.click_element_with_wait(l.LOGIN_BUTTON)

    @allure.step("Войти в личный кабинет")
    def login(self):
        self.send_email()
        self.send_password()
        self.click_login_button()
