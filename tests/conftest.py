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
