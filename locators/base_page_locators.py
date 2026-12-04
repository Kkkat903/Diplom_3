from selenium.webdriver.common.by import By


class BasePageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH,"//a[.//p[text()='Конструктор']]") #Кнопка Конструктор
    ORDER_FEED_BUTTON = (By.XPATH,"//a[.//p[text()='Лента Заказов']]") #Кнопка Лента заказов
    
    INGREDIENT_BUN = (By.CSS_SELECTOR,"a[href='/ingredient/6ae327a87e8698001b542b38']") #Ингредиент Булка
    TEXT_DETAILS_OF_INGREDIENT = (By.XPATH,'//h2[text()="Детали ингредиента"]') #Заголовок Детали ингредиента
    CLOSE_DETAILS_WINDOW_BUTTON = (By.CLASS_NAME,"Modal_modal__close__TnseK") #Кнопка закрытия окна
    
    CONSTRUCTOR_DROP_AREA = (By.CLASS_NAME,"constructor-element__row") #Зона отображения ингредиентов в заказе
    INGREDIENT_COUNTER = (By.CLASS_NAME, "counter_counter__num__3nue1") #Счетчик ингредиента

    CREATE_ORDER_BUTTON = (By.CLASS_NAME,"button_button_type_primary__1O7Bx") #Кнопка Оформить заказ

    ORDER_NUMBER = (By.CSS_SELECTOR,"h2.Modal_modal__title__2L34m") #Номер заказа
    CLOSE_MODAL_BUTTON = (By.CSS_SELECTOR,"button.Modal_modal__close_modified__3V5XS") #Кнопка закрытия окна
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div.Modal_modal_overlay__x2ZCr")