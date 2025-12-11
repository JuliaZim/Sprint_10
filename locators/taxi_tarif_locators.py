from selenium.webdriver.common.by import By

TAXI_TARIF_FORM = (By.CLASS_NAME, "tariff-cards")
TAXI_TARIF_CARDS = (By.XPATH, "//div[@class='tariff-cards']/div")

WORK_TARIF = (By.XPATH, "//div[text()='Рабочий' and @class='tcard-title']/parent::div")
SLEEP_TARIF = (By.XPATH, "//div[text()='Сонный' and @class='tcard-title']/parent::div")
VACATION_TARIF = (
    By.XPATH,
    "//div[text()='Отпускной' and @class='tcard-title']/parent::div",
)
TALK_TARIF = (
    By.XPATH,
    "//div[text()='Разговорчивый' and @class='tcard-title']/parent::div",
)
CHEERUP_TARIF = (
    By.XPATH,
    "//div[text()='Утешительный' and @class='tcard-title']/parent::div",
)
GLANCY_TARIF = (
    By.XPATH,
    "//div[text()='Глянцевый' and @class='tcard-title']/parent::div",
)

WORK_INFO_BTN = (By.XPATH, "//button[@data-for='tariff-card-0']")
SLEEP_INFO_BTN = (By.XPATH, "//button[@data-for='tariff-card-1']")
VACATION_INFO_BTN = (By.XPATH, "//button[@data-for='tariff-card-2']")
TALK_INFO_BTN = (By.XPATH, "//button[@data-for='tariff-card-3']")
CHEERUP_INFO_BTN = (By.XPATH, "//button[@data-for='tariff-card-4']")
GLANCY_INFO_BTN = (By.XPATH, "//button[@data-for='tariff-card-5']")

