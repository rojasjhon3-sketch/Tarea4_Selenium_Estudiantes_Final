# Tarea 4 – Aplicación de estudiantes y pruebas automatizadas
## Aplicación desplegada

La aplicación web EduGestión se encuentra disponible mediante GitHub Pages.

**Enlace para acceder a la aplicación:**

[**Abrir EduGestión**](https://rojasjhon3-sketch.github.io/Tarea4_Selenium_Estudiantes_Final/app/)

**Credenciales de demostración:**
- Correo: `admin@edugestion.test`
- Contraseña: `Admin123!`



## 1. Contenido
- `app/`: aplicación web EduGestión (login y CRUD de estudiantes).
- `tests/`: pruebas automatizadas con Selenium y pytest.
- `evidencias/`: capturas PNG generadas durante cada escenario.
- `reports/`: ubicación prevista para el reporte HTML.

## 2. Requisitos
- Python 3.10 o superior.
- Google Chrome actualizado.
- Conexión a Internet durante la primera instalación para descargar dependencias.
- Selenium 4 utiliza Selenium Manager para resolver el controlador del navegador.

## 3. Credenciales de demostración
- Correo: `admin@edugestion.test`
- Contraseña: `Admin123!`

Son credenciales de demostración. No utilizar este ejemplo como sistema de autenticación para producción.

## 4. Ejecutar la aplicación (Windows)
Abre una terminal en la carpeta raíz del proyecto y ejecuta:

```powershell
py -m http.server 8000 --directory app
```

Abre `http://127.0.0.1:8000` en Chrome.

## 5. Preparar el entorno de pruebas
En otra terminal, desde la carpeta raíz:

```powershell
py -m venv .venv
.venv\\Scripts\\activate
py -m pip install -r requirements.txt
```

## 6. Ejecutar las pruebas y generar reporte
Con la aplicación todavía ejecutándose:

```powershell
py -m pytest --html=reports/reporte.html --self-contained-html
```

El reporte se genera en `reports/reporte.html`. Las capturas se guardan en `evidencias/`.

Para ejecutar un archivo específico:
```powershell
py -m pytest tests/test_login.py
py -m pytest tests/test_students.py
```

## 7. Consideraciones importantes
- Los registros se guardan en `localStorage` del navegador.
- Cada prueba abre una sesión de navegador nueva. Los datos de demostración se inicializan si el almacenamiento está vacío.
- El proyecto contiene escenarios de login y CRUD. Revisa el estado de las pruebas en tu equipo antes de presentar resultados.
- Las pruebas modifican datos de demostración; puedes limpiar los datos desde las herramientas de desarrollo del navegador (Application > Local Storage) o borrar el almacenamiento del sitio.
- Este es un proyecto académico de demostración, no un sistema listo para producción. El login se valida en el cliente y no debe utilizarse para proteger datos reales.
