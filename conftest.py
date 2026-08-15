import pytest
from selenium import webdriver

from data import BASE_URL, ADDRESS_1, ADDRESS_2
from pages.main_page import MainPage
from pages.taxi_order_page import TaxiOrderPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get(BASE_URL)
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@pytest.fixture
def taxi_order_page(driver):
    main_page = MainPage(driver)

    main_page.set_route(ADDRESS_1, ADDRESS_2)
    main_page.select_fast_mode()
    main_page.click_call_taxi_button()

    return TaxiOrderPage(driver)