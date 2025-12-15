from selenium.webdriver.common.by import By

class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def login(self, user, password):
        self.driver.find_element(By.ID, "user-name").send_keys(user)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()

from selenium.webdriver.common.by import By

def is_error_displayed(self):
    return self.driver.find_element(By.CLASS_NAME, "error-message-container").is_displayed()


import logging
from selenium.webdriver.common.by import By

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        logging.info("Abriendo página de login")
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username, password):
        logging.info(f"Ingresando usuario: {username}")
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
