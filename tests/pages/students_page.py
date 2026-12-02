from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

class StudentsPage:
    NEW = (By.ID, "new-student-btn")
    CODE = (By.ID, "student-code")
    NAME = (By.ID, "student-name")
    EMAIL = (By.ID, "student-email")
    CAREER = (By.ID, "student-career")
    STATUS = (By.ID, "student-status")
    SAVE = (By.CSS_SELECTOR, '[data-testid="save-student"]')
    ERROR = (By.ID, "student-error")
    SEARCH = (By.ID, "search-input")
    ROWS = (By.CSS_SELECTOR, '[data-testid="student-list"] tr')

    def __init__(self, driver):
        self.driver = driver

    def open_new(self):
        self.driver.find_element(*self.NEW).click()

    def fill(self, code, name, email, career="Desarrollo de Software", status="Activo"):
        for locator, value in [(self.CODE,code),(self.NAME,name),(self.EMAIL,email)]:
            field = self.driver.find_element(*locator)
            field.clear()
            if value is not None:
                field.send_keys(value)
        Select(self.driver.find_element(*self.CAREER)).select_by_visible_text(career)
        Select(self.driver.find_element(*self.STATUS)).select_by_visible_text(status)

    def save(self):
        self.driver.find_element(*self.SAVE).click()

    def error(self):
        return self.driver.find_element(*self.ERROR).text

    def rows(self):
        return self.driver.find_elements(*self.ROWS)

    def search(self, value):
        field = self.driver.find_element(*self.SEARCH)
        field.clear()
        field.send_keys(value)

    def login_demo(self):
        from tests.pages.login_page import LoginPage
        LoginPage(self.driver).login("admin@edugestion.test", "Admin123!")
        LoginPage(self.driver).dashboard_visible()
