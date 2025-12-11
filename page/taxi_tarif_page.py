from typing import Tuple
from page.base_page import BasePage
from locators import taxi_tarif_locators
import allure

from selenium.webdriver.remote.webelement import WebElement

Locator = Tuple[str, str]


class TaxiTarifPage(BasePage):
    @allure.step("Ожидание видимости формы выбора тарифа такси")
    def wait_taxi_tarif_block_visible(self) -> WebElement:
        return self.wait_for_element_to_be_visible(taxi_tarif_locators.TAXI_TARIF_FORM)

    @allure.step("Проверка, что один из тарифов активен")
    def check_active_tarif(self) -> bool:
        tarif_list: list = self.find_elements(taxi_tarif_locators.TAXI_TARIF_CARDS)
        class_list: list = []
        for el in tarif_list:
            class_list.append(el.get_attribute("class"))

        if class_list.count("tcard active") == 1:
            return True
        else:
            return False

    @allure.step("Выбрать тариф")
    def click_tarif(self, tarif_locator: Locator) -> None:
        self.click_element(tarif_locator)

    @allure.step("кликнуть кнопку Инфо у выбранного тарифа")
    def click_info(self, info_locator: Locator) -> None:
        self.click_element(info_locator)

    @allure.step("Проверка описания тарифа")
    def check_info_tarif(
        self,
        title_locator: Locator,
        prefix_locator: Locator,
        icon_locator: Locator,
        postfix_locator: Locator,
        exp_title: str,
        exp_prefix: str,
        exp_icon: str,
        exp_postfix: str,
    ) -> bool:
        act_title: str = self.wait_for_element_to_be_visible(title_locator).text
        act_prefix: str = self.wait_for_element_to_be_visible(prefix_locator).text
        act_icon: str = self.wait_for_element_to_be_visible(icon_locator).get_attribute(
            "src"
        )
        act_postfix: str = self.wait_for_element_to_be_visible(postfix_locator).text
        if (
            act_title == exp_title
            and act_prefix == exp_prefix
            and exp_icon == act_icon
            and act_postfix == exp_postfix
        ):
            return True
        else:
            return False
