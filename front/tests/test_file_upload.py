from front.utils.driver_factory import get_driver
from front.pages.file_upload_page import FileUploadPage
import os
import time
import pytest

def test_upload_exitoso():
    """
    Escenario exitoso: subir archivo correctamente
    """
    driver = get_driver()
    page = FileUploadPage(driver)

    page.open()
    # Ajusta la ruta a un archivo que tengas en tu PC
    file_path = os.path.abspath("front/tests/sample.txt")
    page.upload_file(file_path)

    assert page.get_message() == "File Uploaded!"

    time.sleep(7)  # 
    driver.quit()


def test_upload_sin_archivo():
    """
    Escenario fallido: intentar subir sin archivo
    Selenium no permite enviar string vacío a send_keys,
 
    """
    driver = get_driver()
    page = FileUploadPage(driver)
    page.open()

    # Validamos que intentar subir sin archivo genere excepción
    with pytest.raises(Exception):
        page.upload_file("")  # no enviamos archivo

    driver.quit()