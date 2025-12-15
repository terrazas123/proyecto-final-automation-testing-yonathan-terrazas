from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_catalogo(driver):
    # Login primero
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)

    # Validar título
    assert inventory.get_title() == "Products"

    # Validar productos
    productos = inventory.get_products()
    assert len(productos) > 0

    # Mostrar nombre y precio del primero
    nombre = inventory.get_first_product_name()
    precio = inventory.get_first_product_price()
    print(f"Primer producto: {nombre} - {precio}")
