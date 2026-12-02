from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    PRODUCTS = {
        "Sauce Labs Backpack": "add-to-cart-sauce-labs-backpack",
        "Sauce Labs Bolt T-Shirt": "add-to-cart-sauce-labs-bolt-t-shirt",
        "Sauce Labs Onesie": "add-to-cart-sauce-labs-onesie",
    }

    def __init__(self, driver: WebDriver) -> None:
        """Инициализировать страницу с браузером driver (WebDriver).

        Returns: None.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def add_product(self, product_name: str) -> None:
        """Добавить товар с названием product_name (str) в корзину.

        Returns: None.
        """
        button_id = self.PRODUCTS[product_name]
        self.wait.until(
            EC.element_to_be_clickable((By.ID, button_id))
        ).click()

    def open_cart(self) -> None:
        """Перейти в корзину.

        Returns: None.
        """
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()
