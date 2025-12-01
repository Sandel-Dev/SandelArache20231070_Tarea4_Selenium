import time
import json

from selenium.webdriver.common.by import By
from pages.login_page import LoginPage

VALID_USER = "admin"
VALID_PASSWORD = "1234"


def login_as_admin_with_clean_tasks(driver):
    """
    Crea el usuario admin en localStorage, borra sus tareas
    y entra a tasks.html con la lista limpia.
    """

    users = [{"username": VALID_USER, "password": VALID_PASSWORD}]
    users_json = json.dumps(users)

    driver.execute_script(
        "window.localStorage.setItem(arguments[0], arguments[1]);",
        "users",
        users_json,
    )

    driver.execute_script(
        """
        window.localStorage.removeItem('tasks_admin');
        window.localStorage.removeItem('nextTaskId_admin');
        """
    )

    login = LoginPage(driver)
    login.login(VALID_USER, VALID_PASSWORD)
    time.sleep(1)

    assert "tasks" in driver.current_url.lower()

def crear_tarea(driver, nombre, descripcion):
    """Crea una tarea usando el formulario de la página de tareas."""

    driver.find_element(By.ID, "btnAddTask").click()
    time.sleep(0.5)

    name_input = driver.find_element(By.ID, "taskName")
    desc_input = driver.find_element(By.ID, "taskDescription")

    name_input.clear()
    name_input.send_keys(nombre)

    desc_input.clear()
    desc_input.send_keys(descripcion)

    driver.find_element(By.ID, "btnSaveTask").click()
    time.sleep(1)


def obtener_ultima_fila(driver):
    """Devuelve la última fila de la tabla de tareas."""
    rows = driver.find_elements(By.CSS_SELECTOR, "#taskTableBody tr")
    assert len(rows) > 0
    return rows[-1]

def test_TC12_limite_caracteres_creacion(driver):
    """
    TC12 - Crear una tarea con nombre muy largo (prueba de límite de caracteres).
    Verificamos que la tarea se guarde y que el texto mostrado no sea vacío.
    """
    login_as_admin_with_clean_tasks(driver)

    nombre_largo = "X" * 120
    descripcion = "Descripción de prueba con nombre largo."

    crear_tarea(driver, nombre_largo, descripcion)

    last_row = obtener_ultima_fila(driver)
    celdas = last_row.find_elements(By.TAG_NAME, "td")
    nombre_mostrado = celdas[1].text

    assert len(nombre_mostrado) > 0
    assert len(nombre_mostrado) <= len(nombre_largo)

def test_TC13_editar_tarea_campo_obligatorio_vacio(driver):
    """
    TC13 - Intentar editar una tarea y dejar el campo 'Nombre' vacío.
    Debe mostrarse un mensaje de error y no cambiar el nombre original.
    """
    login_as_admin_with_clean_tasks(driver)

    crear_tarea(driver, "Tarea original", "Desc original")

    row = obtener_ultima_fila(driver)
    celdas = row.find_elements(By.TAG_NAME, "td")
    nombre_original = celdas[1].text

    btn_editar = row.find_element(By.XPATH, ".//button[contains(text(), 'Editar')]")
    btn_editar.click()
    time.sleep(0.5)

    name_input = driver.find_element(By.ID, "taskName")
    name_input.clear()  

    driver.find_element(By.ID, "btnSaveTask").click()
    time.sleep(0.5)

    error_text = driver.find_element(By.ID, "formError").text.strip()
    assert error_text != ""

    row_after = obtener_ultima_fila(driver)
    nombre_despues = row_after.find_elements(By.TAG_NAME, "td")[1].text
    assert nombre_despues == nombre_original

def test_TC14_editar_tarea_limite_caracteres(driver):
    """
    TC14 - Editar una tarea usando un nombre muy largo (límite de caracteres).
    Verificamos que se actualice y que el nombre no quede vacío.
    """
    login_as_admin_with_clean_tasks(driver)

    crear_tarea(driver, "Nombre corto", "Descripción corta")

    row = obtener_ultima_fila(driver)

    btn_editar = row.find_element(By.XPATH, ".//button[contains(text(), 'Editar')]")
    btn_editar.click()
    time.sleep(0.5)

    nombre_largo = "Y" * 150

    name_input = driver.find_element(By.ID, "taskName")
    name_input.clear()
    name_input.send_keys(nombre_largo)

    driver.find_element(By.ID, "btnSaveTask").click()
    time.sleep(1)

    row_after = obtener_ultima_fila(driver)
    nombre_mostrado = row_after.find_elements(By.TAG_NAME, "td")[1].text

    assert len(nombre_mostrado) > 0
    assert len(nombre_mostrado) <= len(nombre_largo)

def test_TC15_error_tecnico_en_eliminacion_simulado(driver):
    """
    TC15 - 'Error técnico al eliminar' (negativo opcional).
    Aquí comprobamos que al intentar eliminar se muestre un diálogo
    de confirmación (alert) y que podamos cancelarlo sin que falle la app.
    """
    login_as_admin_with_clean_tasks(driver)

    crear_tarea(driver, "Tarea a eliminar", "Desc eliminar")

    row = obtener_ultima_fila(driver)

    btn_eliminar = row.find_element(By.XPATH, ".//button[contains(text(), 'Eliminar')]")
    btn_eliminar.click()
    time.sleep(0.5)

    alert = driver.switch_to.alert
    msg = alert.text.lower()

    assert "eliminar" in msg or "seguro" in msg

    alert.dismiss()
    time.sleep(1)

    rows_after = driver.find_elements(By.CSS_SELECTOR, "#taskTableBody tr")
    assert len(rows_after) >= 1