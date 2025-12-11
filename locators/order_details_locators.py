from selenium.webdriver.common.by import By

PHONE_INPUT_BTN = (By.CLASS_NAME, "np-text")
PAYMENT = (By.CLASS_NAME, "pp-text")
COMMENT_INPUT = (By.ID, "comment")
REQUIREMENTS_ORDER_BLOCK = (By.CLASS_NAME, "reqs-header")
ORDER_TAXI_BTN = (By.CLASS_NAME, "smart-button")

TITLE_WAIT_TAXI_WINDOW = (By.XPATH, "//div[text()='Поиск машины']")
TIME_WAIT_TAXI_WINDOW = (By.CLASS_NAME, "order-header-time")
CANCEL_BTN_WAIT_TAXI_WINDOW = (
    By.XPATH,
    '//div[text()="Отменить"]/preceding-sibling::button[@class="order-button"]',
)
DETAILS_BTN_WAIT_TAXI_WINDOW = (
    By.XPATH,
    '//div[text()="Детали"]/preceding-sibling::button[@class="order-button"]',
)

TITLE_SUCCESS_TAXI_WINDOW = (By.XPATH, "//div[contains(.,' мин. и приедет')]")
CAR_NUMBER = (By.CLASS_NAME, "number")
CAR_ICON = (By.XPATH, "//img[@alt='Car']")

DRIVER_RATING = (By.CLASS_NAME, "order-btn-rating")
DRIVER_IMG = (By.XPATH, "//div[@class='order-btn-rating']/following-sibling::img")
DRIVER_NAME = (
    By.XPATH,
    "//div[@class='order-btn-rating']/parent::div/following-sibling::div",
)
