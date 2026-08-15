from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class MainPage(BasePage):
    FROM_INPUT = (By.ID, "from")
    TO_INPUT = (By.ID, "to")

    ROUTE_POINTS = (
        By.CSS_SELECTOR,
        ".ymaps-2-1-79-route-pin"
    )

    ROUTE_SELECTION_BLOCK = (
        By.CSS_SELECTOR,
        ".type-picker.shown"
    )

    ROUTE_RESULT_TEXT = (
        By.CSS_SELECTOR,
        ".results-text .text"
    )

    ROUTE_DURATION = (
        By.CSS_SELECTOR,
        ".results-text .duration"
    )

    OPTIMAL_MODE = (
        By.XPATH,
        "//div[contains(@class, 'mode') "
        "and text()='Оптимальный']"
    )

    FAST_MODE = (
        By.XPATH,
        "//div[contains(@class, 'mode') "
        "and text()='Быстрый']"
    )

    CUSTOM_MODE = (
        By.XPATH,
        "//div[contains(@class, 'mode') "
        "and text()='Свой']"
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

    def set_from_address(self, address):
        self.set_value(
            self.FROM_INPUT,
            address
        )

    def set_to_address(self, address):
        self.set_value(
            self.TO_INPUT,
            address
        )

    def set_route(self, from_address, to_address):
        self.set_from_address(from_address)
        self.set_to_address(to_address)

    def get_route_points_count(self):
        return self.get_elements_count(
            self.ROUTE_POINTS
        )

    def is_route_selection_block_displayed(self):
        return self.is_displayed(
            self.ROUTE_SELECTION_BLOCK
        )

    def get_route_result_text(self):
        return self.get_text(
            self.ROUTE_RESULT_TEXT
        )

    def get_route_duration(self):
        return self.get_text(
            self.ROUTE_DURATION
        )

    def select_optimal_mode(self):
        self.click(
            self.OPTIMAL_MODE
        )

    def select_fast_mode(self):
        self.click(
            self.FAST_MODE
        )

    def select_custom_mode(self):
        self.click(
            self.CUSTOM_MODE
        )

    def is_optimal_mode_active(self):
        classes = self.get_attribute(
            self.OPTIMAL_MODE,
            "class"
        )

        return "active" in classes.split()

    def is_fast_mode_active(self):
        classes = self.get_attribute(
            self.FAST_MODE,
            "class"
        )

        return "active" in classes.split()

    def is_custom_mode_active(self):
        classes = self.get_attribute(
            self.CUSTOM_MODE,
            "class"
        )

        return "active" in classes.split()

    def get_transport_types_count(self):
        return self.get_visible_elements_count(
            self.TRANSPORT_TYPES
        )

    def select_drive_type(self):
        self.click(
            self.DRIVE_TYPE
        )

    def is_drive_type_active(self):
        classes = self.get_attribute(
            self.DRIVE_TYPE,
            "class"
        )

        return "active" in classes.split()

    def is_call_taxi_button_enabled(self):
        return self.is_enabled(
            self.CALL_TAXI_BUTTON
        )

    def click_call_taxi_button(self):
        self.click(
            self.CALL_TAXI_BUTTON
        )

    def is_book_button_enabled(self):
        return self.is_enabled(
            self.BOOK_BUTTON
        )