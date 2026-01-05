from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from front.pages.base_page import BasePage

class DropdownPage(BasePage):

    URL = "https://the-internet.herokuapp.com/dropdown"
    DROPDOWN = (By.ID, "dropdown")

    def open(self):
        self.driver.get(self.URL)

    def select_option(self, value):
        select = Select(self.driver.find_element(*self.DROPDOWN))
        select.select_by_value(value)

    def get_selected_option(self):
        select = Select(self.driver.find_element(*self.DROPDOWN))
        return select.first_selected_option.text