from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_ITEMS = (By.CLASS_NAME, "cart_item")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализировать страницу с браузером driver (WebDriver).

        Returns: None.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_item_names(self) -> list[str]:
        """Вернуть список названий товаров в корзине (list[str])."""
        items = self.wait.until(
            EC.presence_of_all_elements_located(self.CART_ITEMS)
        )
        return [
            item.find_element(By.CLASS_NAME, "inventory_item_name").text
            for item in items
        ]

    def checkout(self) -> None:
        """Перейти к оформлению заказа.

        Returns: None.
        """
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()
