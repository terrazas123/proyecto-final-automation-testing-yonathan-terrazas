import logging
import os

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/test_execution.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)



import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver():
    # Configuración de Chrome
    options = Options()
    options.add_argument("--start-maximized")
    # Podés descomentar la siguiente línea si no querés que se abra la ventana
    # options.add_argument("--headless")

    service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    driver.get("https://www.saucedemo.com/")

    yield driver  # <- devuelve el driver a cada test
    driver.quit()  # <- se cierra después de cada test

from pages.login_page import LoginPage

def test_login(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")


import pytest
import os
from datetime import datetime

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            screenshots_dir = "reports/screenshots"
            os.makedirs(screenshots_dir, exist_ok=True)

            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            test_name = item.name
            file_name = f"{test_name}_{timestamp}.png"
            file_path = os.path.join(screenshots_dir, file_name)

            driver.save_screenshot(file_path)



import pytest
from selenium import webdriver
from datetime import datetime
import os

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            os.makedirs("reports/screenshots", exist_ok=True)
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            screenshot_path = f"reports/screenshots/{screenshot_name}"
            driver.save_screenshot(screenshot_path)
