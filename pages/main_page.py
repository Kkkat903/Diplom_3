from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators as bp
import allure


class MainPage(BasePage):

    @allure.step("Нажать на Лента заказов")
    def click_order_feed_button(self):
        self.click_element_with_wait(bp.ORDER_FEED_BUTTON)

    @allure.step("Нажать на ингредиент")
    def click_igredient(self):
        self.click_element_with_wait(bp.INGREDIENT_BUN)

    @allure.step("Получить значение счётчика ингредиента")
    def get_ingredient_counter(self,locator):
        element = self.wait_visible(locator)
        return int(element.text)

    @allure.step("Закрыть окно ингредиента")
    def close_ingredient_modal(self):
        self.click_element_with_wait(bp.CLOSE_DETAILS_WINDOW_BUTTON)

    @allure.step("Нажать на Оформить заказ")
    def click_create_order(self):
        self.click_element_with_wait(bp.CREATE_ORDER_BUTTON)

    @allure.step("Закрыть окно с номером заказа")
    def click_close_model_button(self):
        button = self.wait_visible(bp.CLOSE_MODAL_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)
        self.wait_invisible(bp.CLOSE_MODAL_BUTTON)