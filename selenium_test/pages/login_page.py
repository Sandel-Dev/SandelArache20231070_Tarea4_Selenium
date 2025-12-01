from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def set_username(self, username: str):
        username_input = self.driver.find_element(By.ID, "username")
        username_input.clear()
        username_input.send_keys(username)

    def set_password(self, password: str):
        password_input = self.driver.find_element(By.ID, "password")
        password_input.clear()
        password_input.send_keys(password)

    def click_login(self):
        btn_login = self.driver.find_element(By.ID, "btnLogin")
        btn_login.click()

    def login(self, username: str, password: str):
        """Completa el formulario de login y hace clic en Iniciar sesión."""
        self.set_username(username)
        self.set_password(password)
        self.click_login()

    def get_error_message(self) -> str:
        """Devuelve el mensaje de error de login (si existe)."""
        try:
            el = self.driver.find_element(By.ID, "loginError")
            return el.text.strip()
        except Exception:
            return ""

    def open_register_modal(self):
        """Abre el modal de registro haciendo clic en el botón 'Registrarse'."""
        btn_open = self.driver.find_element(By.ID, "openRegister")
        btn_open.click()

    def set_new_username(self, username: str):
        el = self.driver.find_element(By.ID, "newUsername")
        el.clear()
        el.send_keys(username)

    def set_new_password(self, password: str):
        el = self.driver.find_element(By.ID, "newPassword")
        el.clear()
        el.send_keys(password)

    def set_new_password_confirm(self, password: str):
        el = self.driver.find_element(By.ID, "newPasswordConfirm")
        el.clear()
        el.send_keys(password)

    def click_register(self):
        btn = self.driver.find_element(By.ID, "btnRegister")
        btn.click()

    def cancel_register(self):
        btn = self.driver.find_element(By.ID, "cancelRegister")
        btn.click()

    def register(self, username: str, password: str, confirm: str):
        """
        Flujo completo de registro:
        abre el modal, llena los campos y hace clic en 'Crear cuenta'.
        """
        self.open_register_modal()
        self.set_new_username(username)
        self.set_new_password(password)
        self.set_new_password_confirm(confirm)
        self.click_register()

    def get_register_error(self) -> str:
        """Devuelve el mensaje de error del formulario de registro (si existe)."""
        try:
            el = self.driver.find_element(By.ID, "registerError")
            return el.text.strip()
        except Exception:
            return ""
