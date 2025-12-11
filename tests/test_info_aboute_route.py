from page.main_page import MainPage
from data import data
import pytest
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement


class TestInfoAboutRoute:
    @allure.title("Проверка информации о выбранном маршруте")
    @allure.description(
        "Заполняем поля Откуда и Куда. Проверяем, что отображается блок с выбором вида маршрута, типа транспорта и блок с текстом о времени и стоимости"
    )
    @allure.feature("Детали маршрута")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_get_details_info_about_route(self, fill_addresses: MainPage) -> None:
        main_page: MainPage = fill_addresses
        assert main_page.wait_mode_block_visible().is_displayed
        assert main_page.wait_types_block_visible().is_displayed
        assert main_page.wait_result_block_visible().is_displayed

    @allure.title("Проверка информации о выбранном маршруте, если ввели одинаковый адрес в поля Откуда и Куда")
    @allure.description(
        f"Заполняем поля Откуда и Куда одинаковым адресом. Проверяем, что в блоке с результатом отображается {data.same_addresses_text} и {data.same_addresses_duration}"
    )
    @allure.feature("Детали маршрута")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_from)], indirect=True
    )
    def test_route_duration_adresses_is_same(self, fill_addresses: MainPage) -> None:
        main_page: MainPage = fill_addresses
        assert (
            main_page.wait_result_cost_text_visible().text == data.same_addresses_text
        )
        assert (
            main_page.wait_result_duration_visible().text
            == data.same_addresses_duration
        )
