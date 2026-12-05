from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators as bp
from locators.feed_page_locators import FeedPageLocators as f
import allure


class FeedPage(BasePage):

    @allure.step("Нажать на кнопку Конструктор")
    def click_constructor_button(self):
        self.click_element_with_wait(bp.CONSTRUCTOR_BUTTON)

    @allure.step("Нажать на кнопку Личный Кабинет")
    def click_personal_account_button(self):
        self.click_element_with_wait(f.PERSONAL_ACCOUNT_BUTTON)

