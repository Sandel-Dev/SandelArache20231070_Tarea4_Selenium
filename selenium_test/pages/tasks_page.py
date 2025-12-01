from selenium.webdriver.common.by import By


class TasksPage:
    def __init__(self, driver):
        self.driver = driver

    BTN_ADD = (By.ID, "btnAddTask")
    ROWS = (By.CSS_SELECTOR, "#taskTableBody tr")
    EMPTY_MESSAGE = (By.ID, "emptyMessage")

    NAME = (By.ID, "taskName")
    DESCRIPTION = (By.ID, "taskDescription")
    BTN_SAVE = (By.ID, "btnSaveTask")
    BTN_LOGOUT = (By.ID, "btnLogout")

    def get_task_count(self):
        return len(self.driver.find_elements(*self.ROWS))

    def is_empty_message_visible(self):
        elem = self.driver.find_element(*self.EMPTY_MESSAGE)
        return elem.is_displayed()

    def click_add_task(self):
        self.driver.find_element(*self.BTN_ADD).click()

    def fill_form(self, name, description):
        name_input = self.driver.find_element(*self.NAME)
        desc_input = self.driver.find_element(*self.DESCRIPTION)

        name_input.clear()
        name_input.send_keys(name)

        desc_input.clear()
        desc_input.send_keys(description)

    def save_task(self):
        self.driver.find_element(*self.BTN_SAVE).click()

    def logout(self):
        self.driver.find_element(*self.BTN_LOGOUT).click()

    def get_first_task_name(self):
        rows = self.driver.find_elements(*self.ROWS)
        if not rows:
            return None
        first_row = rows[0]
    
        name_cell = first_row.find_elements(By.TAG_NAME, "td")[1]
        return name_cell.text
