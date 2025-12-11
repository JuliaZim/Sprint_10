from page.main_page import MainPage
from page.taxi_tarif_page import TaxiTarifPage
from page.order_details_page import OrderDetailsPage
from data import data
from locators import taxi_tarif_locators

import pytest
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement


class TestOrderTaxi:
    @allure.title("Проверка деталей при заказе такси")
    @allure.description(
        "Заполняем поля Откуда и Куда. Выбираем вид Оптимальный. Нажимаем Вызвать такси. Выбираем тариф Рабочий. Проверяем, что отображается поле телефон, Способ оплаты, Комментарий длят водителя и блок Требования заказа, а также кнопка Ввести номер и заказать"
    )
    @allure.feature("Заказ Такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_details_order(self, driver: WebDriver, order_taxi: MainPage) -> None:
        main_page: MainPage = order_taxi
        taxi_tarif_page = TaxiTarifPage(driver)
        taxi_tarif_page.click_tarif(taxi_tarif_locators.WORK_TARIF)
        order_page = OrderDetailsPage(driver)
        assert order_page.wait_phone_input_btn().is_displayed()
        assert order_page.wait_payment().is_displayed()
        assert order_page.wait_comment_input().is_displayed()
        assert order_page.wait_reqs_order_block().is_displayed()
        assert order_page.wait_order_taxi_btn().is_displayed()

    @allure.title("Проверка окно ожидания машины")
    @allure.description(
        f"Заполняем поля Откуда и Куда. Выбираем вид Оптимальный. Нажимаем Вызвать такси. Выбираем тариф Рабочий. Нажимаем кнопку Ввести номер и заказать. ПРоверяем, что открылось окно ожидания: Заголовок: Поиск машины, Таймер обратного отсчета в правом верхнем углу, Кнопки: Отменить, Детали"
    )
    @allure.feature("Заказ Такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_wait_window(self, driver, order_taxi: MainPage) -> None:
        main_page: MainPage = order_taxi
        taxi_tarif_page = TaxiTarifPage(driver)
        taxi_tarif_page.click_tarif(taxi_tarif_locators.WORK_TARIF)
        order_page = OrderDetailsPage(driver)
        order_page.click_order_taxi_btn()
        assert order_page.wait_title_wait_window_visible()
        assert order_page.wait_time_wait_window_visible()
        assert order_page.wait_cancel_btn_wait_window_visible()
        assert order_page.wait_details_btn_wait_window_visible()

    @allure.title("Проверка окна успешного заказа такси")
    @allure.description(
        f"Заполняем поля Откуда и Куда. Выбираем вид Оптимальный. Нажимаем Вызвать такси. Выбираем тариф Рабочий. Нажимаем кнопку Ввести номер и заказать. Дожидаемся окончания таймера отсчета. проверяем окно успеха: Заголовок: n мин. и приедет, Номер автомобиля и картинка тарифа в правом верхнем углу, Блок с информацией о водителе: Имя, фото, рейтинг в правом верхнем углу фото, Кнопки: Отменить, Детали"
    )
    @allure.feature("Заказ Такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_order_window(self, driver, order_taxi: MainPage) -> None:
        main_page: MainPage = order_taxi
        taxi_tarif_page = TaxiTarifPage(driver)
        taxi_tarif_page.click_tarif(taxi_tarif_locators.WORK_TARIF)
        order_page = OrderDetailsPage(driver)
        order_page.click_order_taxi_btn()
        order_page.wait_timer_is_over()
        assert order_page.wait_title_succes_order_window().is_displayed()
        assert order_page.wait_driver_name_visible().is_displayed()
        assert order_page.wait_driver_img_visible().is_displayed()
        assert order_page.wait_driver_rating_visible().is_displayed()
        assert order_page.wait_cancel_btn_wait_window_visible().is_displayed()
        assert order_page.wait_details_btn_wait_window_visible().is_displayed()
