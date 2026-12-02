import allure
from selenium import webdriver

from cart_page import CartPage
from checkout_page import CheckoutPage
from inventory_page import InventoryPage
from login_page import LoginPage


@allure.title("Проверка корзины и итоговой стоимости")
@allure.description("Проверка трех товаров и итоговой суммы 58.29 USD.")
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop_total() -> None:
    with allure.step("Запустить Chrome"):
        driver = webdriver.Chrome()
    try:
        with allure.step("Открыть магазин и авторизоваться"):
            LoginPage(driver).open().login("standard_user", "secret_sauce")
        inventory = InventoryPage(driver)
        expected_products = [
            "Sauce Labs Backpack",
            "Sauce Labs Bolt T-Shirt",
            "Sauce Labs Onesie",
        ]
        for product in expected_products:
            with allure.step(f"Добавить товар {product}"):
                inventory.add_product(product)
        with allure.step("Открыть корзину"):
            inventory.open_cart()
        cart = CartPage(driver)
        with allure.step("Проверить состав корзины"):
            assert sorted(cart.get_item_names()) == sorted(expected_products)
        with allure.step("Перейти к оформлению заказа"):
            cart.checkout()
        checkout = CheckoutPage(driver)
        with allure.step("Заполнить данные покупателя"):
            checkout.fill_information("Ivan", "Ivanov", "12345")
        with allure.step("Проверить итоговую стоимость 58.29 USD"):
            assert checkout.get_total() == 58.29
    finally:
        with allure.step("Закрыть браузер"):
            driver.quit()
