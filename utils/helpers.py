from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login(driver, username="standard_user", password="secret_sauce"):
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()
    WebDriverWait(driver, 10).until(
        EC.url_contains("/inventory.html")
    )

def add_to_cart(driver, product_index=0):
    buttons = driver.find_elements(By.CLASS_NAME, "btn_inventory")
    buttons[product_index].click()

def open_cart(driver):
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()


import csv

def read_csv(file_path):
    data = []
    with open(file_path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            data.append(row)
    return data
