from selenium.webdriver.common.by import By
from selenium import webdriver

def test_login(driver):
    driver.get("https://www.saucedemo.com/")
    username_field = driver.find_element(By.NAME, "user-name")
    username_field.send_keys('standard_user')

    password_field = driver.find_element(By.NAME, "password")
    password_field.send_keys('secret_sauce')

    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

def select_item(driver):
    add_to_cart_button = driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
    add_to_cart_button.click()

    cart_icon = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
    cart_icon.click()

    checkout_button = driver.find_element(By.ID, "checkout")
    checkout_button.click()

def checkout(driver):
    driver.find_element(By.ID, "first-name").clear()
    driver.find_element(By.ID, "first-name").send_keys('Lecture 9')

    driver.find_element(By.ID, "last-name").clear()
    driver.find_element(By.ID, "last-name").send_keys('Practice')

    driver.find_element(By.ID, "postal-code").clear()
    driver.find_element(By.ID, "postal-code").send_keys('54000')

    continue_button = driver.find_element(By.ID, "continue")
    continue_button.click()

    finish_button = driver.find_element(By.ID, "finish")
    finish_button.click()