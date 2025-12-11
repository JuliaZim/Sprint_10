from selenium.webdriver.common.by import By

FROM_ADDRESS_POINT = (By.XPATH, '(//ymaps[@id])[1]/ymaps')
TO_ADDRESS_POINT = (By.XPATH, '(//ymaps[@id])[2]/ymaps')
FROM_POINT = (By.XPATH, "//ymaps[contains(@class, 'label-0')]")
TO_POINT = (By.XPATH, "//ymaps[contains(@class, 'label-1')]")
REDUCE_MAPS = (By.XPATH, "(//ymaps[@class ='ymaps-2-1-79-zoom__icon ymaps-2-1-79-float-button-icon'])[2]")