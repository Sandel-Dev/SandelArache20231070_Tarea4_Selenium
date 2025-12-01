import time
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.tasks_page import TasksPage

VALID_USER = "selenium"
VALID_PASSWORD = "1234"


def login_and_go_to_tasks(driver):
    """Función auxiliar: hace login con el usuario predeterminado y devuelve la página de tareas."""
    login = LoginPage(driver)
    login.login(VALID_USER, VALID_PASSWORD)
    time.sleep(1)
    return TasksPage(driver)

def limpiar_tareas_usuario_selenium(driver):
    """Borra todas las tareas del usuario selenium directamente en localStorage."""
    driver.execute_script("""
        localStorage.setItem('tasks_selenium', '[]');
        localStorage.setItem('nextTaskId_selenium', '1');
    """)
    driver.refresh()
    time.sleep(1)

def test_CT06_lista_vacia(driver):
    """CT06 - Visualizar lista de tareas vacía para el usuario selenium"""
    limpiar_tareas_usuario_selenium(driver)
    tasks_page = login_and_go_to_tasks(driver)

    assert tasks_page.get_task_count() == 0
    assert tasks_page.is_empty_message_visible()

def test_CT07_crear_tarea_valida(driver):
    """CT07 - Crear tarea con datos válidos"""
    limpiar_tareas_usuario_selenium(driver)
    tasks_page = login_and_go_to_tasks(driver)

    initial_count = tasks_page.get_task_count()

    tasks_page.click_add_task()
    tasks_page.fill_form("Tarea Selenium", "Descripción de prueba")
    tasks_page.save_task()
    time.sleep(1)

    assert tasks_page.get_task_count() == initial_count + 1

def test_CT08_crear_tarea_campos_vacios(driver):
    """CT08 - Intentar crear tarea con campos vacíos"""
    limpiar_tareas_usuario_selenium(driver)
    tasks_page = login_and_go_to_tasks(driver)

    initial_count = tasks_page.get_task_count()

    tasks_page.click_add_task()
    tasks_page.fill_form("", "")
    tasks_page.save_task()
    time.sleep(1)

    assert tasks_page.get_task_count() == initial_count

def test_CT09_editar_tarea(driver):
    """CT09 - Editar una tarea existente"""
    limpiar_tareas_usuario_selenium(driver)
    tasks_page = login_and_go_to_tasks(driver)

    tasks_page.click_add_task()
    tasks_page.fill_form("Tarea Original", "Descripción original")
    tasks_page.save_task()
    time.sleep(1)

    assert tasks_page.get_task_count() >= 1

    first_edit_btn = driver.find_elements(By.CSS_SELECTOR, ".btn-edit")[0]
    first_edit_btn.click()
    time.sleep(1)

    tasks_page.fill_form("Tarea Editada", "Descripción modificada")
    tasks_page.save_task()
    time.sleep(1)

    first_row_name = tasks_page.get_first_task_name()
    assert first_row_name == "Tarea Editada"

def test_CT10_eliminar_tarea_confirmando(driver):
    """CT10 - Eliminar una tarea confirmando la acción"""
    limpiar_tareas_usuario_selenium(driver)
    tasks_page = login_and_go_to_tasks(driver)

    tasks_page.click_add_task()
    tasks_page.fill_form("Tarea a eliminar", "Para prueba de eliminación")
    tasks_page.save_task()
    time.sleep(1)

    initial_count = tasks_page.get_task_count()
    assert initial_count > 0

    driver.execute_script("window.confirm = () => true;")

    first_delete_btn = driver.find_elements(By.CSS_SELECTOR, ".btn-delete")[0]
    first_delete_btn.click()
    time.sleep(1)

    assert tasks_page.get_task_count() == initial_count - 1

def test_CT11_cancelar_eliminacion(driver):
    """CT11 - Cancelar la eliminación de una tarea (no debe borrarse)"""
    limpiar_tareas_usuario_selenium(driver)
    tasks_page = login_and_go_to_tasks(driver)

    tasks_page.click_add_task()
    tasks_page.fill_form("Tarea para cancelar", "Prueba de cancelación")
    tasks_page.save_task()
    time.sleep(1)

    initial_count = tasks_page.get_task_count()
    assert initial_count > 0

    driver.execute_script("window.confirm = () => false;")

    first_delete_btn = driver.find_elements(By.CSS_SELECTOR, ".btn-delete")[0]
    first_delete_btn.click()
    time.sleep(1)

    assert tasks_page.get_task_count() == initial_count
