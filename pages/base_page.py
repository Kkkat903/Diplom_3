from selenium.webdriver.support import expected_conditions as e
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
import allure
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait(driver,10)

    @allure.step("Дождаться видимости {locator}")
    def wait_visible(self,locator):
        return self.wait.until(e.visibility_of_element_located(locator))

    @allure.step("Дождаться видимости {locator} и нажать на него")
    def click_element_with_wait(self, locator):
        self.wait_clickable(locator).click()

    @allure.step("Дождаться кликабельности {locator}")
    def wait_clickable(self, locator):
        return self.wait.until(e.element_to_be_clickable(locator))

    @allure.step("Получение адреса страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Открыть страницу {url}")
    def open_page(self,url):
        self.driver.get(url)

    @allure.step("Дождаться невидимости {locator}")
    def wait_invisible(self,locator):
        return self.wait.until(e.invisibility_of_element_located(locator))
    
    @allure.step("Перетащить ингредиент в конструктор")
    def drag_and_drop_element(self, source, target):
        source_element = self.driver.find_element(*source)
        target_element = self.driver.find_element(*target)

        if self.driver.name == "chrome":
            ActionChains(self.driver).drag_and_drop(
            source_element, target_element
        ).perform()

        elif self.driver.name == "firefox":
            script = """
            const source = arguments[0];
            const target = arguments[1];

            const dataTransfer = new DataTransfer();

            source.dispatchEvent(new DragEvent('dragstart', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('dragover', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            target.dispatchEvent(new DragEvent('drop', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));

            source.dispatchEvent(new DragEvent('dragend', {
                bubbles: true,
                cancelable: true,
                dataTransfer: dataTransfer
            }));
        """

            self.driver.execute_script(script, source_element, target_element)
    
    @allure.step("Получить текст {locator}")
    def get_text(self,locator):
        return self.wait_visible(locator).text

    @allure.step("Нажать на элемент через JavaScript")
    def click_element_js(self, locator):
        element = self.wait_visible(locator)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Дождаться закрытия модального окна")
    def wait_modal_closed(self):
        self.wait.until(e.invisibility_of_element_located((By.CSS_SELECTOR, "div[class*='Modal_modal_overlay']")))