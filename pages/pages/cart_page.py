from selenium.webdriver.common.by import By

class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def add_first_product_to_cart(self):
        botones = self.driver.find_elements(By.CLASS_NAME, "btn_inventory")
        botones[0].click()

    def get_cart_count(self):
        return self.driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text

    def open_cart(self):
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    def get_cart_item_name(self):
        return self.driver.find_element(By.CLASS_NAME, "inventory_item_name").text


import logging
from selenium.webdriver.common.by import By

class CartPage:

    def __init__(self, driver):
        self.driver = driver

    def add_first_product_to_cart(self):
        logging.info("Agregando primer producto al carrito")
        self.driver.find_elements(By.CLASS_NAME, "btn_inventory")[0].click()

    def open_cart(self):
        logging.info("Abriendo carrito")
        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
