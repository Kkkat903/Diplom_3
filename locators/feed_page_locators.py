from selenium.webdriver.common.by import By


class FeedPageLocators:
    TEXT_ALL_TIME_ORDERS_COUNT = (By.XPATH,"//p[text()='Выполнено за все время:']/following-sibling::p") #Колличество выполненных заказов за все время
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH,"//p[text()='Личный Кабинет']") #Кнопка Личный кабинет
    TEXT_TODAY_ORDERS_COUNT = (By.XPATH,"//p[text()='Выполнено за сегодня:']/following-sibling::p")#Колличество выполненных заказов за сегодня
    ORDERS_IN_PROGRESS = (By.CSS_SELECTOR,"li.text_type_digits-default") #Заказ в работе