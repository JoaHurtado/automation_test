from selenium.webdriver.common.by import By
from front.pages.base_page import BasePage

class FileUploadPage(BasePage):

    URL = "https://the-internet.herokuapp.com/upload"

    CHOOSE_FILE = (By.ID, "file-upload")
    UPLOAD_BUTTON = (By.ID, "file-submit")
    MESSAGE = (By.TAG_NAME, "h3")

    def open(self):
        self.driver.get(self.URL)

    def upload_file(self, file_path):
        self.driver.find_element(*self.CHOOSE_FILE).send_keys(file_path)
        self.driver.find_element(*self.UPLOAD_BUTTON).click()

    def get_message(self):
        return self.driver.find_element(*self.MESSAGE).text