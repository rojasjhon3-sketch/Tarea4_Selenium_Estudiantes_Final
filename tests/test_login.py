import pytest
from tests.pages.login_page import LoginPage

def test_login_camino_feliz(driver):
    page = LoginPage(driver)
    page.login("admin@edugestion.test", "Admin123!")
    assert page.dashboard_visible().is_displayed()

def test_login_credenciales_incorrectas(driver):
    page = LoginPage(driver)
    page.login("admin@edugestion.test", "Incorrecta123")
    assert "Credenciales incorrectas" in page.error_text()

def test_login_campos_vacios(driver):
    page = LoginPage(driver)
    page.login("", "")
    assert "Completa el correo" in page.error_text()

def test_login_correo_invalido(driver):
    page = LoginPage(driver)
    page.login("correo-invalido", "Admin123!")
    assert "Credenciales incorrectas" in page.error_text()
