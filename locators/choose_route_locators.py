from selenium.webdriver.common.by import By

FROM_INPUT = (By.ID, "from")
TO_INPUT = (By.ID, "to")

MODE_ROUTE_BLOCK = (By.CLASS_NAME, "modes-container")
TYPES_ROUTE_BLOCK = (By.CLASS_NAME, "types-container")
RESULT_ROUTE_BLOCK = (By.CLASS_NAME, "results-container")

RESULT_ROUTE_TEXT = (By.XPATH, "//div[@class='text']")
RESULT_ROUTE_DURATION = (By.XPATH, "//div[@class='duration']")

MODE_OPT = (By.XPATH, "//div[text() = 'Оптимальный']")
MODE_FAST = (By.XPATH, "//div[text() = 'Быстрый']")
MODE_OWN = (By.XPATH, "//div[text() = 'Свой']")

TYPE_TAXI = (By.XPATH, "(//img[contains(@src, 'taxi')])[1]/parent::div")
TYPE_WALK = (By.XPATH, "(//img[contains(@src, 'walk')])[1]/parent::div")
TYPE_AUTO = (By.XPATH, "(//img[contains(@src, 'car')])[1]/parent::div")
TYPE_BIKE = (By.XPATH, "(//img[contains(@src, 'bike')])[1]/parent::div")
TYPE_SCOOTER = (By.XPATH, "(//img[contains(@src, 'scooter')])[1]/parent::div")
TYPE_DRIVE = (By.XPATH, "(//img[contains(@src, 'drive')])[1]/parent::div")


ORDER_TAXI_BTN = (By.XPATH, "//button[text()='Вызвать такси']")
RESERV_DRIVE_BTN = (By.XPATH, "//button[text()='Забронировать']")

