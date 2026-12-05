from locators.feed_page_locators import FeedPageLocators as f
from locators.base_page_locators import BasePageLocators as bp
from urls import Url as u
import allure


class TestOrderFeed():
    
    @allure.title("Увеличение счетчика выполненных заказов после создания заказа")
    @allure.description("Проверка увеличения общего счётчика выполненных заказов на 1 после создания нового заказа")
    def test_completed_orders_counter_increases_after_creating_order(self, feed_page, login_page, main_page):
        feed_page.open_page(u.FEED_URL)
        counter = int(feed_page.get_text(f.TEXT_ALL_TIME_ORDERS_COUNT))
        feed_page.click_personal_account_button()
        login_page.login()
        main_page.wait_visible(bp.INGREDIENT_BUN)
        main_page.drag_and_drop_element(bp.INGREDIENT_BUN, bp.CONSTRUCTOR_DROP_AREA)
        main_page.click_create_order()
        main_page.click_close_model_button()
        main_page.click_order_feed_button()
        counter_after = int(feed_page.get_text(f.TEXT_ALL_TIME_ORDERS_COUNT))

        assert counter_after == counter + 1


    @allure.title("Увеличение счетчика заказов за сегодня после создания заказа")
    @allure.description("Проверка увеличения счётчика выполненных за сегодня заказов на 1 после создания нового заказа")
    def test_completed_orders_today_counter_increases_after_creating_order(self, feed_page, login_page, main_page):
        feed_page.open_page(u.FEED_URL)
        counter = int(feed_page.get_text(f.TEXT_TODAY_ORDERS_COUNT))
        feed_page.click_personal_account_button()
        login_page.login()
        main_page.wait_visible(bp.INGREDIENT_BUN)
        main_page.drag_and_drop_element(bp.INGREDIENT_BUN, bp.CONSTRUCTOR_DROP_AREA)
        main_page.click_create_order()
        main_page.click_close_model_button()
        main_page.click_order_feed_button()
        counter_after = int(feed_page.get_text(f.TEXT_TODAY_ORDERS_COUNT))

        assert counter_after == counter + 1


    @allure.title("Отображение номера созданного заказа в разделе «В работе»")
    @allure.description("Проверка появления номера только что созданного заказа в списке заказов раздела «В работе» на странице ленты заказов")
    def test_created_order_number_appears_in_in_progress_section(self, feed_page, login_page, main_page):
        feed_page.click_personal_account_button()
        login_page.login()
        main_page.wait_visible(bp.INGREDIENT_BUN)
        main_page.drag_and_drop_element(bp.INGREDIENT_BUN, bp.CONSTRUCTOR_DROP_AREA)
        main_page.click_create_order()
        order_number = int(main_page.get_text(bp.ORDER_NUMBER))
        main_page.click_close_model_button()
        main_page.click_order_feed_button()
        feed_page.wait_visible(f.ORDERS_IN_PROGRESS)
        orders = feed_page.driver.find_elements(*f.ORDERS_IN_PROGRESS)
        order_numbers = [int(order.text) for order in orders]

        assert order_number in order_numbers