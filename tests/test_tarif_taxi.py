from page.main_page import MainPage
from page.taxi_tarif_page import TaxiTarifPage
from data import data
from data import helpers
import pytest
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement


class TestTarifTaxi:
    
    @allure.title("Проверка блока появления блока с тарифами")
    @allure.description(
        "Проверить, что при нажатии кнопки Вызвать такси на маршруте Быстрый открывается форма заказа со всеми 6 тарифами, один из них активный"
    )
    @allure.feature("Проверка тарифов такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    def test_tarif_block_visible(self, driver: WebDriver, order_taxi: MainPage) -> None:
        main_page: MainPage = order_taxi
        taxi_tarif_page = TaxiTarifPage(driver)
        assert taxi_tarif_page.wait_taxi_tarif_block_visible().is_displayed()
        assert taxi_tarif_page.check_active_tarif()


    @allure.description(
        "Проверить, что при наведении на иконку i в правом верхнем углу каждого тарифа отображается всплывающее окно с описанием тарифа, описание тарифа соответствует ожидаемому"
    )
    @allure.feature("Проверка тарифов такси")
    @pytest.mark.parametrize(
        "fill_addresses", [(data.address_from, data.address_to)], indirect=True
    )
    @pytest.mark.parametrize(
        "tarif_code",
        [
            "work",
            pytest.param(
                "sleep",
                marks=pytest.mark.xfail(
                    reason="Ожидаемый баг: неверное описание тарифа Разговорчивый"
                ),
                id="sleep-xfail",
            ),
            "vacation",
            pytest.param(
                "talk",
                marks=pytest.mark.xfail(
                    reason="Ожидаемый баг: неверное описание тарифа Разговорчивый"
                ),
                id="sleep-xfail",
            ),
            "cheerup",
            "glancy",
        ],
    )
    def test_info_tarif(self, driver: WebDriver, order_taxi: MainPage, tarif_code: str) -> None:
        
        (
            title_locator,
            prefix_locator,
            icon_locator,
            postfix_locator,
            tarif_locator,
            info_locator,
            exp_title,
            exp_prefix,
            exp_icon,
            exp_postfix,
        ) = helpers.build_tariff_case(tarif_code)
        allure.dynamic.title(f"Проверка информации по тарифу {exp_title}")
        main_page: MainPage = order_taxi
        taxi_tarif_page = TaxiTarifPage(driver)
        taxi_tarif_page.click_tarif(tarif_locator)
        taxi_tarif_page.click_info(info_locator)
        result: bool = taxi_tarif_page.check_info_tarif(
            title_locator,
            prefix_locator,
            icon_locator,
            postfix_locator,
            exp_title,
            exp_prefix,
            exp_icon,
            exp_postfix,
        )
        
        assert result

 