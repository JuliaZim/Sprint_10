from typing import Tuple
from page.base_page import BasePage
from locators import choose_route_locators, maps_locators
import allure

from selenium.webdriver.remote.webelement import WebElement

Locator = Tuple[str, str]


class MainPage(BasePage):
    # Действия заполнения адреса
    @allure.step("Заполнение поля Откуда")
    def fill_from_address_input(self, address_from: str) -> None:
        self.send_keys_element(choose_route_locators.FROM_INPUT, address_from)

    @allure.step("Заполнение поля Куда")
    def fill_to_address_input(self, address_to: str) -> None:
        self.send_keys_element(choose_route_locators.TO_INPUT, address_to)

    @allure.step("Заполнение блока с адресами Откуда и Куда")
    def fill_address(self, address_from: str, address_to: str) -> None:
        self.fill_from_address_input(address_from)
        self.fill_to_address_input(address_to)

    # Ожидания на карте
    @allure.step("Ожидание видимосто точки А на карте (откуда)")
    def wait_point_a_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(maps_locators.FROM_POINT)

    @allure.step("Ожидание видимосто точки B на карте (куда)")
    def wait_point_b_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(maps_locators.TO_POINT)

    @allure.step("Ожидание видимосто адреса Откуда на карте")
    def wait_from_address_on_maps(self) -> WebElement:
        return self.wait_for_element_to_be_visible(maps_locators.FROM_ADDRESS_POINT)

    @allure.step("Ожидание видимосто адреса Куда на карте")
    def wait_to_address_on_maps(self) -> WebElement:
        return self.wait_for_element_to_be_visible(maps_locators.TO_ADDRESS_POINT)

    # Действия с картой
    @allure.step("Нажать '-' на карте. Отдаление карты")
    def click_reduce_map(self) -> None:
        self.click_element(maps_locators.REDUCE_MAPS)

    # Действия с блоком выбора маршрута
    # Ожидания блока результатов маршрута

    @allure.step("Ожидание видимости блока выбора вида транспорта")
    def wait_types_block_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            choose_route_locators.TYPES_ROUTE_BLOCK
        )

    @allure.step("Ожидание видимости блока информации по выбранному маршруту")
    def wait_result_block_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            choose_route_locators.RESULT_ROUTE_BLOCK
        )

    @allure.step("Ожидание видимости текста со стоимостью по выбранному маршруту")
    def wait_result_cost_text_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            choose_route_locators.RESULT_ROUTE_TEXT
        )

    @allure.step("Ожидание видимости текста со временем по выбранному маршруту")
    def wait_result_duration_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            choose_route_locators.RESULT_ROUTE_DURATION
        )

    @allure.step("Ожидание кликабельности кнопки Вызвать такси")
    def wait_order_taxi_btn_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(
            choose_route_locators.ORDER_TAXI_BTN
        )

    # Ожидание mode табов
    @allure.step("Ожидание видимости блока с видами Маршрута: Быстрый, Оптимальный, Свой")
    def wait_mode_block_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            choose_route_locators.MODE_ROUTE_BLOCK
        )

    @allure.step("Ожидание кликабельности маршрута Оптимальный")
    def wait_mode_opt_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.MODE_OPT)

    @allure.step("Ожидание кликабельности маршрута Быстрый")
    def wait_mode_fast_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.MODE_FAST)

    @allure.step("Ожидание кликабельности маршрута Свой")
    def wait_mode_own_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.MODE_OWN)

    
    # Ожидания табов выбора транспорта
    @allure.step("Ожидание кликабельности типа транспорта: Авто")
    def wait_type_auto_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.TYPE_AUTO)

    @allure.step("Ожидание кликабельности типа транспорта: Пешком")
    def wait_type_walk_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.TYPE_WALK)

    @allure.step("Ожидание кликабельности типа транспорта: Такси")
    def wait_type_taxi_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.TYPE_TAXI)

    @allure.step("Ожидание кликабельности типа транспорта: Велосипед")
    def wait_type_bike_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.TYPE_BIKE)

    @allure.step("Ожидание кликабельности типа транспорта: Самокат")
    def wait_type_scooter_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.TYPE_SCOOTER)

    @allure.step("Ожидание кликабельности типа транспорта: Драйв")
    def wait_type_drive_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(choose_route_locators.TYPE_DRIVE)

    @allure.step("Ожидание кликабельности кнопки Забронировать, при выборе транспорта Драйв")
    def wait_reserv_drive_btn_clickable(self) -> WebElement:
        return self.wait_for_element_to_be_clickable(
            choose_route_locators.RESERV_DRIVE_BTN
        )

    # Действия с элементами блока
    @allure.step("Выбрать вид маршрута Оптимальный")
    def click_mode_opt(self) -> None:
        self.click_element(choose_route_locators.MODE_OPT)

    @allure.step("Выбрать вид маршрута Свой")
    def click_mode_own(self) -> None:
        self.click_element(choose_route_locators.MODE_OWN)

    @allure.step("Выбрать вид маршрута Быстрый")
    def click_mode_fast(self) -> None:
        self.click_element(choose_route_locators.MODE_FAST)

    @allure.step("Выбрать тип транспорта Драйв")
    def click_type_drive(self) -> None:
        self.click_element(choose_route_locators.TYPE_DRIVE)

    @allure.step("Нажать на кнопку Вызвать такси")
    def click_order_taxi_btn(self) -> None:
        self.click_element(choose_route_locators.ORDER_TAXI_BTN)

    @allure.step("Получить значение атрибута 'class' элемента")
    def get_class(self, locator: Locator) -> str:
        return self.get_attribute(locator, "class")
