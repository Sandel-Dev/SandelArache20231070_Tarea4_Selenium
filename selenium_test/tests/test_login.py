import time
from pages.login_page import LoginPage

VALID_USER = "selenium"
VALID_PASSWORD = "1234"


def test_CT01_login_exitoso(driver):
    """CT01 - Login exitoso con credenciales válidas (usuario predeterminado)"""
    login = LoginPage(driver)

    login.login(VALID_USER, VALID_PASSWORD)
    time.sleep(1)

    assert "tasks" in driver.current_url.lower()


def test_CT02_login_incorrecto(driver):
    """CT02 - Login con contraseña incorrecta"""
    login = LoginPage(driver)

    login.login(VALID_USER, "wrong-password")
    time.sleep(1)

    assert "incorrect" in login.get_login_error().lower()


def test_CT03_login_campos_vacios(driver):
    """CT03 - Login fallido por campos vacíos"""
    login = LoginPage(driver)

    login.login("", "")
    time.sleep(1)

    assert login.get_login_error() != ""
