from urls import Url as u
from locators.base_page_locators import BasePageLocators as bp
import allure


class TestNavigation:

    @allure.title("Переход на главную страницу через кнопку «Конструктор»")
    @allure.description("Проверка перехода на главную страницу при нажатии на кнопку «Конструктор» из ленты заказов")
    def test_click_constructor_button(self, feed_page):
        feed_page.open_page(u.FEED_URL)
        feed_page.click_constructor_button()

        assert feed_page.get_current_url() == u.BASE_URL


    @allure.title("Переход в ленту заказов")
    @allure.description("Проверка перехода в ленту заказов при нажатии на кнопку «Лента заказов»")
    def test_click_order_feed(self, main_page):
        main_page.click_order_feed_button()

        assert main_page.get_current_url() == u.FEED_URL


    @allure.title("Открытие информационного окна нгредиента")
    @allure.description("Проверка открытия модального окна с деталями ингредиента при нажатии на него в конструкторе")
    def test_click_ingredient(self, main_page):
        main_page.click_igredient()

        assert main_page.wait_visible(bp.TEXT_DETAILS_OF_INGREDIENT)


    @allure.title("Закрытие информационного окна ингредиента")
    @allure.description("Проверка закрытия модального окна с деталями ингредиента при нажатии на кнопку закрытия")
    def test_click_cross(self, main_page):
        main_page.click_igredient()
        main_page.close_ingredient_modal()

        assert main_page.wait_invisible(bp.TEXT_DETAILS_OF_INGREDIENT)


    @allure.title("Увеличение счётчика булочки после добавления в заказ")
    @allure.description("Проверка увеличения значения счётчика булочки на 2 после добавления булочки в конструктор заказа")
    def test_ingredient_counter_increases_after_adding_to_order(self, main_page):
        counter_before = main_page.get_ingredient_counter(bp.INGREDIENT_COUNTER)
        main_page.drag_and_drop_element(bp.INGREDIENT_BUN, bp.CONSTRUCTOR_DROP_AREA)
        counter_after = main_page.get_ingredient_counter(bp.INGREDIENT_COUNTER)

        assert counter_after == counter_before + 2