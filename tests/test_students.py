
import uuid
import pytest
from tests.pages.students_page import StudentsPage


@pytest.fixture
def page(driver):
    p = StudentsPage(driver)
    p.login_demo()
    return p


def unique_code():
    return "T" + uuid.uuid4().hex[:7]


def test_crear_estudiante_valido(driver, page):
    page.open_new()
    code = unique_code()
    page.fill(code, "Estudiante Prueba", f"{code.lower()}@test.com")
    page.save()
    assert any(code in row.text for row in page.rows())


def test_crear_estudiante_campos_obligatorios_vacios(driver, page):
    page.open_new()
    page.fill("", "", "")
    page.save()
    assert "Completa todos los campos" in page.error()


def test_crear_estudiante_correo_invalido(driver, page):
    page.open_new()
    page.fill(unique_code(), "Nombre Válido", "correo-invalido")
    page.save()
    assert "correo electrónico válido" in page.error()


def test_crear_estudiante_matricula_duplicada(driver, page):
    page.open_new()
    page.fill("2025-0001", "Otro Estudiante", "otro@test.com")
    page.save()
    assert "Ya existe un estudiante con esa matrícula" in page.error()


def test_crear_estudiante_nombre_por_debajo_del_minimo(driver, page):
    page.open_new()
    page.fill(unique_code(), "AB", "limite@test.com")
    page.save()
    assert "entre 3 y 60 caracteres" in page.error()


def test_consultar_estudiante_existente(driver, page):
    page.search("Ana Martínez")
    assert any("Ana Martínez" in row.text for row in page.rows())


def test_consultar_estudiante_inexistente(driver, page):
    page.search("NO-EXISTE-999")
    assert len(page.rows()) == 0


def test_consultar_busqueda_vacia(driver, page):
    page.search("")
    assert len(page.rows()) >= 1


def test_actualizar_estudiante_existente(driver, page):
    row = next(r for r in page.rows() if "2025-0001" in r.text)
    row.find_element("css selector", "button[data-action='edit']").click()
    name = driver.find_element("id", "student-name")
    name.clear()
    name.send_keys("Ana Martínez Actualizada")
    driver.find_element("css selector", '[data-testid="save-student"]').click()
    assert any("Ana Martínez Actualizada" in r.text for r in page.rows())


def test_actualizar_correo_invalido(driver, page):
    row = next(r for r in page.rows() if "2025-0002" in r.text)
    row.find_element("css selector", "button[data-action='edit']").click()
    email = driver.find_element("id", "student-email")
    email.clear()
    email.send_keys("correo-invalido")
    driver.find_element("css selector", '[data-testid="save-student"]').click()
    assert "correo electrónico válido" in page.error()


def test_actualizar_nombre_longitud_maxima(driver, page):
    row = next(r for r in page.rows() if "2025-0002" in r.text)
    row.find_element("css selector", "button[data-action='edit']").click()
    name = driver.find_element("id", "student-name")
    name.clear()
    name.send_keys("N" * 60)
    driver.find_element("css selector", '[data-testid="save-student"]').click()
    assert any(("N" * 60) in r.text for r in page.rows())


def test_eliminar_estudiante_existente(driver, page, monkeypatch):
    driver.execute_script("window.confirm = () => true;")
    page.open_new()
    code = unique_code()
    page.fill(code, "Para Eliminar", f"{code.lower()}@test.com")
    page.save()
    row = next(r for r in page.rows() if code in r.text)
    row.find_element("css selector", "button[data-action='delete']").click()
    assert all(code not in r.text for r in page.rows())


def test_eliminar_registro_cancelado(driver, page):
    driver.execute_script("window.confirm = () => false;")
    row = next(r for r in page.rows() if "2025-0003" in r.text)
    row.find_element("css selector", "button[data-action='delete']").click()
    assert any("2025-0003" in r.text for r in page.rows())


def test_crear_estudiante_matricula_por_debajo_del_minimo(driver, page):
    page.open_new()
    page.fill("ABC", "Nombre Válido", "minimo@test.com")
    page.save()
    assert "matrícula debe tener entre 4 y 12" in page.error()


def test_crear_estudiante_matricula_longitud_maxima(driver, page):
    page.open_new()
    code = "A" * 12
    page.fill(code, "Nombre Válido", "maximo@test.com")
    page.save()
    assert any(code in row.text for row in page.rows())


def test_crear_estudiante_correo_duplicado(driver, page):
    page.open_new()
    page.fill(unique_code(), "Otro Estudiante", "ana.martinez@test.com")
    page.save()
    assert "Ya existe un estudiante con ese correo" in page.error()

def test_crear_estudiante_nombre_longitud_minima(driver, page):
    page.open_new()
    code = unique_code()
    page.fill(code, "Ana", f"{code.lower()}@test.com")
    page.save()
    assert any(code in row.text for row in page.rows())


def test_crear_estudiante_matricula_longitud_minima(driver, page):
    page.open_new()
    code = "M" + uuid.uuid4().hex[:3]
    page.fill(code, "Nombre Válido", f"{code.lower()}@test.com")
    page.save()
    assert any(code in row.text for row in page.rows())
