from page.main_page import MainPage
from data import data
from locators import choose_route_locators
import pytest
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement


class TestPreparingOrderTaxi:
    @allure.title("Проверка переключения вида маршрута на Оптимальный")
    @allure.description(
        "Заполняем поля Откуда и Куда. Проверка, что при переключении между видами маршрута (Оптимальный\Быстрый) происходит смена активного таба и пересчет времени и стоимости маршрута"
    )
    @allure.feature("Подготовка к заказу такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_switch_mode_opt_order(self, fill_addresses: MainPage) -> None:
        main_page: MainPage = fill_addresses
        main_page.wait_mode_opt_clickable()
        fast_route_time = main_page.wait_result_cost_text_visible().text
        main_page.click_mode_opt()
        opt_route_time = main_page.wait_result_cost_text_visible().text
        assert (
            main_page.get_class(choose_route_locators.MODE_OPT) == "mode active"
        ), f"Статус таба Оптимальный не переключился на активный. Class !='mode active'"
        assert (
            fast_route_time != opt_route_time
        ), f"Время в пути по быстрому маршруту {fast_route_time} равно времени маршруту по оптимальному пути {opt_route_time}"


    @allure.title("Проверка перключения вида маршрута на Свой")
    @allure.description(
        "Заполняем поля Откуда и Куда. Проверка, что при переключении на вид маршрута Свой происходит смена активного таба и становятся активны типы передвижения (Машина, Пешком, Такси, Велосипед, Самокат, Драйв)"
    )
    @allure.feature("Подготовка к заказу такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_switch_mode_own_order(self, fill_addresses: MainPage) -> None:
        main_page: MainPage = fill_addresses
        main_page.wait_mode_opt_clickable()
        main_page.click_mode_own()
        assert (
            main_page.get_class(choose_route_locators.MODE_OWN) == "mode active"
        ), f"Статус таба Свой не переключился на активный. Class !='mode active'"
        assert "disabled" not in main_page.get_class(
            choose_route_locators.TYPE_AUTO
        ), f"Таб Авто задизейблен"
        assert "disabled" not in main_page.get_class(
            choose_route_locators.TYPE_WALK
        ), f"Таб Пешком задизейблен"
        assert "disabled" not in main_page.get_class(
            choose_route_locators.TYPE_TAXI
        ), f"Таб Такси задизейблен"
        assert "disabled" not in main_page.get_class(
            choose_route_locators.TYPE_BIKE
        ), f"Таб Велосипед задизейблен"
        assert "disabled" not in main_page.get_class(
            choose_route_locators.TYPE_SCOOTER
        ), f"Таб Самокат задизейблен"
        assert "disabled" not in main_page.get_class(
            choose_route_locators.TYPE_DRIVE
        ), f"Таб Драйв задизейблен"


    @allure.title("Проверка кнопки Вызвать Такси на маршруте Быстрый")
    @allure.description(
        "Заполняем поля Откуда и Куда. Проверка, что при выборе вида маршрута Быстрый активна кнопка Вызвать такси"
    )
    @allure.feature("Подготовка к заказу такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_order_taxi_btn_active(self, fill_addresses: MainPage) -> None:
        main_page: MainPage = fill_addresses
        main_page.wait_mode_opt_clickable()
        main_page.click_mode_fast()
        assert main_page.wait_order_taxi_btn_clickable().is_displayed()

    @allure.title("Проверка кнопки Забронировать на маршруте Свой/Драйв")
    @allure.description(
        "Заполняем поля Откуда и Куда. Проверка, что при выборе вида маршрута Свой, типа передвижения Драйв активна кнопка Забронировать"
    )
    @allure.feature("Подготовка к заказу такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_reserv_drive_btn_active(self, fill_addresses: MainPage) -> None:
        main_page: MainPage = fill_addresses
        main_page.wait_mode_opt_clickable()
        main_page.click_mode_own()
        main_page.click_type_drive()
        assert main_page.wait_reserv_drive_btn_clickable().is_displayed()
