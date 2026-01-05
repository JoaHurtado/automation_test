from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from front.pages.base_page import BasePage

class DynamicControlsPage(BasePage):

    URL = "https://the-internet.herokuapp.com/dynamic_controls"

    ENABLE_BUTTON = (By.CSS_SELECTOR, "#input-example button")
    INPUT_FIELD = (By.CSS_SELECTOR, "#input-example input")
    MESSAGE = (By.ID, "message")

    def open(self):
        self.driver.get(self.URL)

    def enable_input(self):
        self.driver.find_element(*self.ENABLE_BUTTON).click()
        # Espera hasta que aparezca mensaje de que está habilitado
        WebDriverWait(self.driver, 10).until(
            EC.text_to_be_present_in_element(self.MESSAGE, "It's enabled!")
        )

    def is_input_enabled(self):
        return self.driver.find_element(*self.INPUT_FIELD).is_enabled()