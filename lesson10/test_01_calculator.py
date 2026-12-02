import allure
from selenium import webdriver

from calculator_page import CalculatorPage


@allure.title("Сложение 7 и 8 с задержкой")
@allure.description("Проверка результата сложения с задержкой 45 секунд.")
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator() -> None:
    with allure.step("Запустить Chrome"):
        driver = webdriver.Chrome()
    try:
        page = CalculatorPage(driver)
        with allure.step("Открыть калькулятор"):
            page.open()
        with allure.step("Установить задержку 45 секунд"):
            page.set_delay(45)
        for button in ("7", "+", "8", "="):
            with allure.step(f"Нажать кнопку {button}"):
                page.click_button(button)
        with allure.step("Проверить, что результат равен 15"):
            assert page.get_result("15") == "15"
    finally:
        with allure.step("Закрыть браузер"):
            driver.quit()
