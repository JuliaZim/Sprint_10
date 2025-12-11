from locators import info_tarif_locators, taxi_tarif_locators
from data import data
import allure

@allure.step('Получение универсальных локаторов описания тарифов и ожидаемого результата описания')
def build_tariff_case(code: str):
    """
    code: 'work', 'sleep', 'vacation', 'talk', 'cheerup', 'glancy'
    """
    upper = code.upper()
    lower = code.lower()

    title_locator = getattr(info_tarif_locators, f"{upper}_INFO_TITLE")
    prefix_locator = getattr(info_tarif_locators, f"{upper}_INFO_PREFIX")
    icon_locator = getattr(info_tarif_locators, f"{upper}_INFO_ICON")
    postfix_locator = getattr(info_tarif_locators, f"{upper}_INFO_POSTFIX")

    tarif_locator = getattr(taxi_tarif_locators, f"{upper}_TARIF")
    info_locator = getattr(taxi_tarif_locators, f"{upper}_INFO_BTN")

    exp_title = getattr(data, f"{lower}_info_title")
    exp_prefix = getattr(data, f"{lower}_info_prefix")
    exp_icon = getattr(data, f"{lower}_info_icon")
    exp_postfix = getattr(data, f"{lower}_info_postfix")

    return (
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
    )