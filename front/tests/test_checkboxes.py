from front.utils.driver_factory import get_driver
from front.pages.checkboxes_page import CheckboxesPage
import time


def test_checkbox_seleccionado_exitoso():
    driver = get_driver()
    page = CheckboxesPage(driver)

    page.open()
    page.check_checkbox(0)

    assert page.is_checkbox_selected(0) is True

    time.sleep(5)
    driver.quit()


def test_checkbox_no_seleccionado():
    driver = get_driver()
    page = CheckboxesPage(driver)

    page.open()

    assert page.is_checkbox_selected(0) is False

    time.sleep(5)
    driver.quit()