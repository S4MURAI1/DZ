from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    URL = (
        "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html"
    )
    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    RESULT = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализировать страницу с браузером driver (WebDriver).

        Returns: None.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 60)

    def open(self) -> "CalculatorPage":
        """Открыть калькулятор и вернуть объект страницы."""
        self.driver.get(self.URL)
        return self

    def set_delay(self, seconds: int) -> None:
        """Установить задержку seconds в секундах (int).

        Returns: None.
        """
        field = self.wait.until(
            EC.visibility_of_element_located(self.DELAY_INPUT)
        )
        field.clear()
        field.send_keys(str(seconds))

    def click_button(self, value: str) -> None:
        """Нажать кнопку с текстом value (str).

        Returns: None.
        """
        locator = (By.XPATH, f"//span[normalize-space()='{value}']")
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def get_result(self, expected: str) -> str:
        """Дождаться значения expected (str) и вернуть текст экрана."""
        self.wait.until(EC.text_to_be_present_in_element(
            self.RESULT, expected
        ))
        return self.driver.find_element(*self.RESULT).text.strip()
