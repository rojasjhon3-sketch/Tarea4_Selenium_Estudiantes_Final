from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    EMAIL = (By.ID, "login-email")
    PASSWORD = (By.ID, "login-password")
    SUBMIT = (By.CSS_SELECTOR, '[data-testid="login-submit"]')
    ERROR = (By.ID, "login-error")
    NEW_STUDENT = (By.ID, "new-student-btn")

    def __init__(self, driver):
        self.driver = driver

    def login(self, email, password):
        self.driver.find_element(*self.EMAIL).clear()
        self.driver.find_element(*self.EMAIL).send_keys(email)
        self.driver.find_element(*self.PASSWORD).clear()
        self.driver.find_element(*self.PASSWORD).send_keys(password)
        self.driver.find_element(*self.SUBMIT).click()

    def dashboard_visible(self):
        return WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(self.NEW_STUDENT))

    def error_text(self):
        return self.driver.find_element(*self.ERROR).text
