from selenium.webdriver.common.by import By


class LoginPage:
    EMAIL_INPUT = (By.XPATH,"//label[text()='Email']/following-sibling::input") #Поле ввода email
    PASSWORD_INPUT = (By.XPATH,"//label[text()='Пароль']/following-sibling::input") #Поле ввода пароля
    LOGIN_BUTTON = (By.CLASS_NAME,"button_button_type_primary__1O7Bx") #Кнопка Войти
