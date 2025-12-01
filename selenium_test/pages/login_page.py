from selenium.webdriver.common.by import By
import time


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    username_input = (By.ID, "username")
    password_input = (By.ID, "password")
    btn_login = (By.ID, "btnLogin")
    login_error = (By.ID, "loginError")

    btn_open_register = (By.ID, "openRegister")
    register_modal = (By.ID, "registerModal")
    new_user_input = (By.ID, "newUsername")
    new_pass_input = (By.ID, "newPassword")
    confirm_pass_input = (By.ID, "newPasswordConfirm")
    btn_register = (By.ID, "btnRegister")
    register_error = (By.ID, "registerError")

    def login(self, username, password):
        self.driver.find_element(*self.username_input).clear()
        self.driver.find_element(*self.username_input).send_keys(username)

        self.driver.find_element(*self.password_input).clear()
        self.driver.find_element(*self.password_input).send_keys(password)

        self.driver.find_element(*self.btn_login).click()

    def abrir_modal_registro(self):
        self.driver.find_element(*self.btn_open_register).click()
        time.sleep(0.5)

    def registrar_usuario(self, username, pass1, pass2):
        self.driver.find_element(*self.new_user_input).clear()
        self.driver.find_element(*self.new_user_input).send_keys(username)

        self.driver.find_element(*self.new_pass_input).clear()
        self.driver.find_element(*self.new_pass_input).send_keys(pass1)

        self.driver.find_element(*self.confirm_pass_input).clear()
        self.driver.find_element(*self.confirm_pass_input).send_keys(pass2)

        self.driver.find_element(*self.btn_register).click()

    def get_login_error(self):
        return self.driver.find_element(*self.login_error).text

    def get_register_error(self):
        return self.driver.find_element(*self.register_error).text
