from selenium.webdriver.common.by import By
from front.pages.base_page import BasePage

class CheckboxesPage(BasePage):

    URL = "https://the-internet.herokuapp.com/checkboxes"

    CHECKBOXES = (By.CSS_SELECTOR, "input[type='checkbox']")

    def open(self):
        self.driver.get(self.URL)

    def get_checkboxes(self):
        return self.driver.find_elements(*self.CHECKBOXES)

    def check_checkbox(self, index):
        checkbox = self.get_checkboxes()[index]
        if not checkbox.is_selected():
            checkbox.click()

    def is_checkbox_selected(self, index):
        return self.get_checkboxes()[index].is_selected()