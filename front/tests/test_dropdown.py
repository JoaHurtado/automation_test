from front.utils.driver_factory import get_driver
from front.pages.dropdown_page import DropdownPage
import time

def test_dropdown_exitoso():
    driver = get_driver()
    page = DropdownPage(driver)

    page.open()
    page.select_option("1")  # Selecciona Option 1

    assert page.get_selected_option() == "Option 1"

    time.sleep(5)
    driver.quit()


def test_dropdown_no_seleccionado():
    driver = get_driver()
    page = DropdownPage(driver)

    page.open()

    # Validar que la opción por defecto sea "Please select an option"
    assert page.get_selected_option() == "Please select an option"

    time.sleep(5)
    driver.quit()