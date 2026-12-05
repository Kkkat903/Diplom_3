from selenium.webdriver.common.by import By


class BasePageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH,"//a[.//p[text()='Конструктор']]") #Кнопка Конструктор
    ORDER_FEED_BUTTON = (By.XPATH,"//a[.//p[text()='Лента Заказов']]") #Кнопка Лента заказов
    
    INGREDIENT_BUN = (By.XPATH, "//a[.//img[@alt='Краторная булка N-200i']]") #Ингредиент Булка
    TEXT_DETAILS_OF_INGREDIENT = (By.XPATH,'//h2[text()="Детали ингредиента"]') #Заголовок Детали ингредиента
    CLOSE_DETAILS_WINDOW_BUTTON = (By.XPATH, "//button[@type='button']") #Кнопка закрытия окна
    
    CONSTRUCTOR_DROP_AREA = (By.CLASS_NAME,"constructor-element__row") #Зона отображения ингредиентов в заказе
    INGREDIENT_COUNTER = (By.XPATH, "//div[contains(@class, 'counter_counter')]//p") #Счетчик ингредиента

    CREATE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']") #Кнопка Оформить заказ

    ORDER_NUMBER = (By.CSS_SELECTOR, "h2.text_type_digits-large") #Номер заказа
    CLOSE_MODAL_BUTTON = (By.XPATH, "//button[@type='button']") #Кнопка закрытия окна
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']")