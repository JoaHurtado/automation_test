from front.utils.driver_factory import get_driver
from front.pages.dynamic_controls_page import DynamicControlsPage
import time

def test_enable_input_exitoso():
    driver = get_driver()
    page = DynamicControlsPage(driver)

    page.open()
    page.enable_input()

    assert page.is_input_enabled() is True

    time.sleep(2)
    driver.quit()


def test_input_deshabilitado():
    driver = get_driver()
    page = DynamicControlsPage(driver)

    page.open()

    assert page.is_input_enabled() is False

    time.sleep(2)
    driver.quit()