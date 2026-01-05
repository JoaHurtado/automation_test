from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from front.pages.base_page import BasePage

class JavaScriptAlertsPage(BasePage):

    URL = "https://the-internet.herokuapp.com/javascript_alerts"

    ALERT_BUTTON = (By.XPATH, "//button[text()='Click for JS Alert']")
    CONFIRM_BUTTON = (By.XPATH, "//button[text()='Click for JS Confirm']")
    PROMPT_BUTTON = (By.XPATH, "//button[text()='Click for JS Prompt']")
    RESULT_TEXT = (By.ID, "result")

    def open(self):
        self.driver.get(self.URL)

    def click_alert(self):
        self.driver.find_element(*self.ALERT_BUTTON).click()
        alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
        alert.accept()

    def click_confirm_accept(self):
        self.driver.find_element(*self.CONFIRM_BUTTON).click()
        alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
        alert.accept()

    def click_confirm_cancel(self):
        self.driver.find_element(*self.CONFIRM_BUTTON).click()
        alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
        alert.dismiss()

    def click_prompt(self, text):
        self.driver.find_element(*self.PROMPT_BUTTON).click()
        alert = WebDriverWait(self.driver, 5).until(EC.alert_is_present())
        alert.send_keys(text)
        alert.accept()

    def get_result_text(self):
        return self.driver.find_element(*self.RESULT_TEXT).text