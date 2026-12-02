import os
from pathlib import Path
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = os.getenv("APP_URL", "http://127.0.0.1:8000")

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")
    # Para ejecutar sin interfaz, descomenta la línea siguiente:
    # options.add_argument("--headless=new")
    browser = webdriver.Chrome(options=options)  # Selenium Manager administra el driver
    browser.get(BASE_URL)
    yield browser
    browser.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        browser = item.funcargs.get("driver")
        if browser:
            folder = Path("evidencias")
            folder.mkdir(exist_ok=True)
            safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.name)
            browser.save_screenshot(str(folder / f"{safe_name}.png"))
