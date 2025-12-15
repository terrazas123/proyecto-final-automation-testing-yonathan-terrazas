from selenium.webdriver.common.by import By

class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    def get_title(self):
        return self.driver.find_element(By.CLASS_NAME, "title").text

    def get_products(self):
        return self.driver.find_elements(By.CLASS_NAME, "inventory_item")

    def get_first_product_name(self):
        products = self.get_products()
        return products[0].find_element(By.CLASS_NAME, "inventory_item_name").text

    def get_first_product_price(self):
        products = self.get_products()
        return products[0].find_element(By.CLASS_NAME, "inventory_item_price").text


import logging
from selenium.webdriver.common.by import By

class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

    def get_title(self):
        logging.info("Obteniendo título del inventario")
        return self.driver.find_element(By.CLASS_NAME, "title").text

    def get_first_product(self):
        logging.info("Obteniendo primer producto del catálogo")
        items = self.driver.find_elements(By.CLASS_NAME, "inventory_item")
        name = items[0].find_element(By.CLASS_NAME, "inventory_item_name").text
        price = items[0].find_element(By.CLASS_NAME, "inventory_item_price").text
        return name, price
