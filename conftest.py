from typing import Generator

import pytest
from data import urls
from data import data
from page.main_page import MainPage
import allure
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

# Фикстура
@allure.step("Запуск браузера")
@pytest.fixture(scope='function')
def driver() -> Generator[WebDriver, None, None]:
    driver = webdriver.Chrome()
    driver.get(urls.url)
    driver.maximize_window()
    yield driver
    driver.quit()

@allure.step("Заполнение полей Откуда и Куда. Уменьшение карты")
@pytest.fixture(scope='function')
def fill_addresses(driver: WebDriver, request) -> MainPage:
    address_from, address_to = request.param
    main_page = MainPage(driver)
    main_page.fill_address(address_from, address_to)
    main_page.click_reduce_map()
    return main_page

@allure.step("Переход на страницу выбора тарифа и заказа такси по кнопке Вызвать такси в  Быстром маршруте")
@pytest.fixture(scope='function')
def order_taxi(fill_addresses):
    main_page: MainPage = fill_addresses
    main_page.wait_mode_opt_clickable()
    main_page.click_mode_fast()
    main_page.wait_order_taxi_btn_clickable()
    main_page.click_order_taxi_btn()
    return main_page