import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.helpers import login, add_to_cart, open_cart

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless")  # opcional: ejecuta sin abrir ventana
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

# --- TEST 1: LOGIN AUTOMATIZADO ---
def test_login(driver):
    login(driver)
    assert "/inventory.html" in driver.current_url
    assert "Swag Labs" in driver.page_source or "Products" in driver.page_source

# --- TEST 2: VERIFICAR CATÁLOGO ---
def test_catalogo(driver):
    login(driver)
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_item"))
    )
    titulo = driver.find_element(By.CLASS_NAME, "title").text
    assert titulo in ["Products", "Swag Labs"]
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0

    nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = productos[0].find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"Primer producto: {nombre} - {precio}")

# --- TEST 3: AGREGAR AL CARRITO ---
def test_agregar_al_carrito(driver):
    login(driver)
    add_to_cart(driver, product_index=0)
    contador = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert contador == "1"

    open_cart(driver)
    item = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert item != ""
