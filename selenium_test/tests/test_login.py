import time
import json
from pages.login_page import LoginPage

VALID_USER = "admin"
VALID_PASSWORD = "1234"

def test_TC01_login_exitoso(driver):
    """TC01 - Login exitoso con credenciales válidas"""
    login = LoginPage(driver)

    users = [{"username": VALID_USER, "password": VALID_PASSWORD}]
    users_json = json.dumps(users)

    driver.execute_script(
        "window.localStorage.setItem(arguments[0], arguments[1]);",
        "users",
        users_json,
    )

    login.login(VALID_USER, VALID_PASSWORD)
    time.sleep(1)

    assert "tasks" in driver.current_url.lower()

def test_TC02_login_incorrecto(driver):
    """TC02 - Login con contraseña incorrecta"""
    login = LoginPage(driver)
    login.login(VALID_USER, "wrong_password")
    time.sleep(1)
    assert "incorrect" in login.get_error_message().lower()

def test_TC03_login_campos_vacios(driver):
    """TC03 - Login con campos vacíos"""
    login = LoginPage(driver)
    login.login("", "")
    time.sleep(1)
    assert login.get_error_message() != ""

def test_TC04_registro_exitoso(driver):
    """TC04 - Registro exitoso de un nuevo usuario"""
    login = LoginPage(driver)

    unique_username = f"selenium_user_{int(time.time())}"

    login.register(unique_username, "1234", "1234")
    time.sleep(1)

    assert "tasks" in driver.current_url.lower()

def test_TC05_registro_usuario_existente(driver):
    """TC05 - Registro con usuario ya existente debe mostrar error"""
    login = LoginPage(driver)

    existing_username = "usuario_existente_tc05"

    users = [{"username": existing_username, "password": "1234"}]
    users_json = json.dumps(users)

    driver.execute_script(
        "window.localStorage.setItem(arguments[0], arguments[1]);",
        "users",
        users_json,
    )

    login.register(existing_username, "1234", "1234")
    time.sleep(1)

    error_text = login.get_register_error().lower()
    assert "existe" in error_text or "ya existe" in error_text
