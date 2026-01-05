from front.utils.driver_factory import get_driver
from front.pages.javascript_alerts_page import JavaScriptAlertsPage
import time

def test_alert_exitoso():
    driver = get_driver()
    page = JavaScriptAlertsPage(driver)

    page.open()
    page.click_alert()
    assert page.get_result_text() == "You successfully clicked an alert"

    time.sleep(2)
    driver.quit()


def test_confirm_accept():
    driver = get_driver()
    page = JavaScriptAlertsPage(driver)

    page.open()
    page.click_confirm_accept()
    assert page.get_result_text() == "You clicked: Ok"

    time.sleep(2)
    driver.quit()


def test_confirm_cancel():
    driver = get_driver()
    page = JavaScriptAlertsPage(driver)

    page.open()
    page.click_confirm_cancel()
    assert page.get_result_text() == "You clicked: Cancel"

    time.sleep(2)
    driver.quit()


def test_prompt_exitoso():
    driver = get_driver()
    page = JavaScriptAlertsPage(driver)

    page.open()
    page.click_prompt("Leidy QA")
    assert page.get_result_text() == "You entered: Leidy QA"

    time.sleep(2)
    driver.quit()