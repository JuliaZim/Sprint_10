from typing import Tuple
from page.base_page import BasePage
from locators import order_details_locators
import allure

from selenium.webdriver.remote.webelement import WebElement

Locator = Tuple[str, str]


class OrderDetailsPage(BasePage):
    @allure.step("Ожидание видимости поля ввода Телефон")
    def wait_phone_input_btn(self)-> WebElement:
        return self.wait_for_element_to_be_visible(
            order_details_locators.PHONE_INPUT_BTN
        )

    @allure.step("Ожидание видимости поля Способ оплаты")
    def wait_payment(self) -> WebElement:
        return self.wait_for_element_to_be_visible(order_details_locators.PAYMENT)

    @allure.step("Ожидание видимости поля Комментарий для водителя")
    def wait_comment_input(self) -> WebElement:
        return self.wait_for_element_to_be_visible(order_details_locators.COMMENT_INPUT)

    @allure.step("Ожидание видимости блока Требования к заказу")
    def wait_reqs_order_block(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            order_details_locators.REQUIREMENTS_ORDER_BLOCK
        )

    @allure.step("Ожидание видимости кнопки Ввести номер и заказать")
    def wait_order_taxi_btn(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            order_details_locators.ORDER_TAXI_BTN
        )

    @allure.step("Нажать на поле Телефон")
    def click_phone_btn(self) -> None:
        self.click_element(order_details_locators.PHONE_INPUT_BTN)

    @allure.step("Нажать на кнопку Ввести телефон и заказать")
    def click_order_taxi_btn(self) -> None:
        self.click_element(order_details_locators.ORDER_TAXI_BTN)

    @allure.step("Ожидание видимости заголовка окна ожидания машины такси")
    def wait_title_wait_window_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            order_details_locators.TITLE_WAIT_TAXI_WINDOW
        )

    @allure.step("Ожидание видимости времени в окне ожидания машины такси")
    def wait_time_wait_window_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            order_details_locators.TIME_WAIT_TAXI_WINDOW
        )

    @allure.step("Ожидание видимости кнопки отмены")
    def wait_cancel_btn_wait_window_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            order_details_locators.CANCEL_BTN_WAIT_TAXI_WINDOW
        )

    @allure.step("Ожидание видимости кнопки Детали")
    def wait_details_btn_wait_window_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            order_details_locators.DETAILS_BTN_WAIT_TAXI_WINDOW
        )

    @allure.step("Ожидание окончания таймера поиска машины")
    def wait_timer_is_over(self, timeout=40) -> None:
        self.wait_for_element_to_be_invisible(
            order_details_locators.TIME_WAIT_TAXI_WINDOW, timeout
        )

    @allure.step("ОЖидание видимости заголовка окна успешного заказа")
    def wait_title_succes_order_window(self) -> WebElement:
        return self.wait_for_element_to_be_visible(
            order_details_locators.TITLE_SUCCESS_TAXI_WINDOW
        )

    @allure.step("Ожидание видимости номера машины")
    def wait_car_number_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(order_details_locators.CAR_NUMBER)
    
    @allure.step("Ожидание видимости иконки машины")
    def wait_icon_car_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(order_details_locators.CAR_ICON)
    
    @allure.step("Ожидание видимости имени водителя")
    def wait_driver_name_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(order_details_locators.DRIVER_NAME)

    @allure.step("Ожидание видимости аватара водителя")
    def wait_driver_img_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(order_details_locators.DRIVER_IMG)
    
    @allure.step("Ожидание видимости рейтинга водителя")
    def wait_driver_rating_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(order_details_locators.DRIVER_RATING)