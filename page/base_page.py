from typing import Tuple
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement

Locator = Tuple[str, str]


class BasePage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(self.driver, timeout=10)

    # Общие действия с элементами
    def wait_for_element_to_be_clickable(self, locator: Locator) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable(locator))

    def wait_for_element_to_be_visible(self, locator: Locator) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def wait_for_element_to_be_invisible(self, locator: Locator, timeout=20) -> WebElement:
        wait = WebDriverWait(self.driver, timeout=timeout)
        return wait.until(EC.invisibility_of_element_located(locator))


    def find_elements(self, locator: Locator) -> WebElement:
        return self.driver.find_elements(*locator)
    
    def find_element(self, locator: Locator) -> WebElement:
        return self.driver.find_element(*locator)

    def click_element(self, locator: Locator) -> None:
        el: WebElement = self.wait_for_element_to_be_clickable(locator)
        el.click()

    def send_keys_element(self, locator: Locator, value: str) -> WebElement:
        return self.find_element(locator).send_keys(value)

    def get_text_from_element(self, locator: Locator) -> str:
        return self.find_element(locator).text

    def scroll_to_element(self, locator: Locator) -> WebElement:
        return self.driver.execute_script("arguments[0].scrollIntoView();", (locator))

    def get_current_url(self) -> str:
        return self.driver.current_url
    
    def get_attribute(self,locator: Locator, attr_name: str)-> WebElement:
        return self.find_element(locator).get_attribute(attr_name)

    def refresh(self) -> None:
        self.driver.refresh()

