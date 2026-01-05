from front.utils.driver_factory import get_driver
from front.pages.login_page import LoginPage
import time


def test_login_exitoso():
    driver = get_driver()
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("tomsmith", "SuperSecretPassword!")

    message = login_page.get_message()
    assert "You logged into a secure area!" in message

    time.sleep(10)
    driver.quit()


def test_login_fallido():
    driver = get_driver()
    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("usuario_invalido", "password_invalido")

    message = login_page.get_message()
    assert "Your username is invalid!" in message

    time.sleep(10)
    driver.quit()