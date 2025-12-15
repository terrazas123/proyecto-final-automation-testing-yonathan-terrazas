from pages.login_page import LoginPage
from pages.cart_page import CartPage

def test_agregar_al_carrito(driver):
    # Login
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    cart = CartPage(driver)

    # Agregar primer producto
    cart.add_first_product_to_cart()

    # Verificar contador
    assert cart.get_cart_count() == "1"

    # Abrir carrito
    cart.open_cart()

    # Verificar producto en carrito
    assert cart.get_cart_item_name() != ""
