from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    TOTAL = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализировать страницу с браузером driver (WebDriver).

        Returns: None.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_information(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """Заполнить имя, фамилию и индекс (все str), затем продолжить.

        Returns: None.
        """
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        ).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.POSTAL_CODE).send_keys(postal_code)
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def get_total(self) -> float:
        """Вернуть итоговую стоимость заказа (float)."""
        total_text = self.wait.until(
            EC.visibility_of_element_located(self.TOTAL)
        ).text
        return float(total_text.replace("Total: $", "").strip())
