import pytest
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_navegacion_y_filtrado(driver):
    login_page = LoginPage(driver)
    login_page.navigate_to()
    login_page.login_with_credentials("standard_user", "secret_sauce")
    
    inventory_page = InventoryPage(driver)
    assert inventory_page.find_element(inventory_page.PRODUCT_SORT_CONTAINER).is_displayed(), \
        "El contenedor de productos no se desplegó correctamente."

def test_agregar_producto_al_carrito(driver):
    login_page = LoginPage(driver)
    login_page.navigate_to()
    login_page.login_with_credentials("standard_user", "secret_sauce")
    
    inventory_page = InventoryPage(driver)

    inventory_page.add_first_product_to_cart()

    assert inventory_page.get_cart_badge_count() == "1", "Contador de carrito no se actualizó."

def test_flujo_checkout_completo(driver):
    login_page = LoginPage(driver)
    login_page.navigate_to()
    login_page.login_with_credentials("standard_user", "secret_sauce")
    
    inventory_page = InventoryPage(driver)
    inventory_page.add_first_product_to_cart()
    inventory_page.go_to_cart()
    
    driver.find_element(By.ID, "checkout").click()
    
    driver.find_element(By.ID, "first-name").send_keys("Vanesa")
    driver.find_element(By.ID, "last-name").send_keys("Verna Barella")
    driver.find_element(By.ID, "postal-code").send_keys("1408")
    driver.find_element(By.ID, "continue").click()
    
    assert "checkout-step-two.html" in driver.current_url, "No se completó el flujo hacia el checkout."