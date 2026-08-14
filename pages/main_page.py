from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    FROM_INPUT = (By.ID, "from")
    TO_INPUT = (By.ID, "to")

    ROUTE_POINTS = (By.CSS_SELECTOR, ".ymaps-2-1-79-route-pin")

    ROUTE_SELECTION_BLOCK = (By.CSS_SELECTOR, ".type-picker.shown")
    ROUTE_RESULT_TEXT = (By.CSS_SELECTOR, ".results-text .text")
    ROUTE_DURATION = (By.CSS_SELECTOR, ".results-text .duration")

    OPTIMAL_MODE = (
        By.XPATH,
        "//div[contains(@class, 'mode') and text()='Оптимальный']"
    )
    FAST_MODE = (
        By.XPATH,
        "//div[contains(@class, 'mode') and text()='Быстрый']"
    )
    CUSTOM_MODE = (
        By.XPATH,
        "//div[contains(@class, 'mode') and text()='Свой']"
    )

    TRANSPORT_TYPES = (
        By.CSS_SELECTOR,
        ".types-container .type"
    )
    DRIVE_TYPE = (
        By.CSS_SELECTOR,
        ".types-container .type.drive"
    )

    CALL_TAXI_BUTTON = (
        By.XPATH,
        "//button[text()='Вызвать такси']"
    )
    BOOK_BUTTON = (
        By.XPATH,
        "//button[text()='Забронировать']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def set_from_address(self, address):
        from_input = self.wait.until(
            EC.visibility_of_element_located(self.FROM_INPUT)
        )
        from_input.clear()
        from_input.send_keys(address)

    def set_to_address(self, address):
        to_input = self.wait.until(
            EC.visibility_of_element_located(self.TO_INPUT)
        )
        to_input.clear()
        to_input.send_keys(address)

    def set_route(self, from_address, to_address):
        self.set_from_address(from_address)
        self.set_to_address(to_address)

    def get_route_points_count(self):
        route_points = self.wait.until(
            EC.presence_of_all_elements_located(self.ROUTE_POINTS)
        )
        return len(route_points)

    def is_route_selection_block_displayed(self):
        route_selection_block = self.wait.until(
            EC.visibility_of_element_located(self.ROUTE_SELECTION_BLOCK)
        )
        return route_selection_block.is_displayed()

    def get_route_result_text(self):
        route_result_text = self.wait.until(
            EC.visibility_of_element_located(self.ROUTE_RESULT_TEXT)
        )
        return route_result_text.text

    def get_route_duration(self):
        route_duration = self.wait.until(
            EC.visibility_of_element_located(self.ROUTE_DURATION)
        )
        return route_duration.text

    def select_optimal_mode(self):
        optimal_mode = self.wait.until(
            EC.element_to_be_clickable(self.OPTIMAL_MODE)
        )
        optimal_mode.click()

    def select_fast_mode(self):
        fast_mode = self.wait.until(
            EC.element_to_be_clickable(self.FAST_MODE)
        )
        fast_mode.click()

    def select_custom_mode(self):
        custom_mode = self.wait.until(
            EC.element_to_be_clickable(self.CUSTOM_MODE)
        )
        custom_mode.click()

    def is_optimal_mode_active(self):
        optimal_mode = self.wait.until(
            EC.visibility_of_element_located(self.OPTIMAL_MODE)
        )
        return "active" in optimal_mode.get_attribute("class").split()

    def is_fast_mode_active(self):
        fast_mode = self.wait.until(
            EC.visibility_of_element_located(self.FAST_MODE)
        )
        return "active" in fast_mode.get_attribute("class").split()

    def is_custom_mode_active(self):
        custom_mode = self.wait.until(
            EC.visibility_of_element_located(self.CUSTOM_MODE)
        )
        return "active" in custom_mode.get_attribute("class").split()

    def get_transport_types_count(self):
        transport_types = self.wait.until(
            EC.visibility_of_all_elements_located(self.TRANSPORT_TYPES)
        )
        return len(transport_types)

    def select_drive_type(self):
        drive_type = self.wait.until(
            EC.element_to_be_clickable(self.DRIVE_TYPE)
        )
        drive_type.click()

    def is_drive_type_active(self):
        drive_type = self.wait.until(
            EC.visibility_of_element_located(self.DRIVE_TYPE)
        )
        return "active" in drive_type.get_attribute("class").split()

    def is_call_taxi_button_enabled(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.CALL_TAXI_BUTTON)
        )
        return button.is_enabled()

    def click_call_taxi_button(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.CALL_TAXI_BUTTON)
        )
        button.click()

    def is_book_button_enabled(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.BOOK_BUTTON)
        )
        return button.is_enabled()