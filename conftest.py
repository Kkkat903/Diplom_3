import pytest
from selenium import webdriver
from urls import Url as u
from pages.base_page import BasePage as b
from pages.main_page import MainPage as m
from pages.feed_page import FeedPage as f
from pages.login_page import LoginPage as l
import time

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = {
        "chrome": webdriver.Chrome,
        "firefox": webdriver.Firefox
    }

    driver = browser[request.param]()
    driver.maximize_window()
    driver.get(u.BASE_URL)
    time.sleep(2)

    yield driver

    driver.quit()

@pytest.fixture
def feed_page(driver):
    return f(driver)

@pytest.fixture
def main_page(driver):
    return m(driver)

@pytest.fixture
def login_page(driver):
    return l(driver)
