from pages.login_page import LoginPage

def test_login_exitoso(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url

from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

def test_login(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

assert "ERROR" in driver.current_url



def test_login_invalido(driver):
    login = LoginPage(driver)
    login.open()
    login.login("usuario_fake", "clave_fake")

    error = driver.find_element(By.CLASS_NAME, "error-message-container")
    assert error.is_displayed()


import pytest
from pages.login_page import LoginPage
from utils.helpers import read_csv

data = read_csv("data/login_data.csv")

@pytest.mark.parametrize("row", data)
def test_login_parametrizado(driver, row):
    login = LoginPage(driver)
    login.open()
    login.login(row["username"], row["password"])

    if row["expected"] == "success":
        assert "inventory.html" in driver.current_url
    else:
        assert login.is_error_displayed()
