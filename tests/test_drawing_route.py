from page.main_page import MainPage
from data import data
import pytest
from selenium.webdriver.remote.webelement import WebElement
import allure



class TestDrawingRoute:
    @allure.title("Проверка отрисовки маршрута")
    @allure.description(
        "Заполняем поля Откуда и Куда. Проверяем, что введенные адреса отображаются на карте, а также отображаются точки А и В"
    )
    @allure.feature("Отрисовка маршрута")
    @pytest.mark.parametrize("fill_addresses", [(data.address_from, data.address_to)],
                             indirect=True)
    def test_choose_route(self, fill_addresses: MainPage) -> None:
        main_page = fill_addresses
        point_a_element: WebElement = main_page.wait_point_a_visible()
        point_b_element: WebElement = main_page.wait_point_b_visible()
        from_address_on_map_el: WebElement = main_page.wait_from_address_on_maps()
        to_address_on_map_el: WebElement = main_page.wait_to_address_on_maps()
        assert data.address_from in from_address_on_map_el.text, f"{data.address_from} не входит в {from_address_on_map_el.text}"
        assert data.address_to in to_address_on_map_el.text
        assert point_a_element.is_displayed()
        assert point_b_element.is_displayed()
