import re

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class TaxiSearchPage(BasePage):
    ORDER_WINDOW = (
        By.CSS_SELECTOR,
        ".order.shown"
    )

    ORDER_HEADER = (
        By.CSS_SELECTOR,
        ".order-header"
    )

    ORDER_HEADER_TITLE = (
        By.CSS_SELECTOR,
        ".order-header-title"
    )

    CANCEL_BUTTON_TEXT = (
        By.XPATH,
        '//*[contains(@class, "order") '
        'and contains(@class, "shown")]'
        '//*[normalize-space()="Отменить"]'
    )

    DETAILS_BUTTON_TEXT = (
        By.XPATH,
        '//*[contains(@class, "order") '
        'and contains(@class, "shown")]'
        '//*[normalize-space()="Детали"]'
    )

    CANCEL_BUTTON = (
        By.XPATH,
        '//div[contains(@class, "order-btn-group")]'
        '[./div[normalize-space()="Отменить"]]'
        '//button'
    )

    DETAILS_BUTTON = (
        By.XPATH,
        '//div[contains(@class, "order-btn-group")]'
        '[./div[normalize-space()="Детали"]]'
        '//button'
    )

    CAR_NUMBER = (
        By.CSS_SELECTOR,
        ".order-number .number"
    )

    CAR_IMAGE = (
        By.CSS_SELECTOR,
        '.order-number img[alt="Car"]'
    )

    DRIVER_NAME = (
        By.XPATH,
        '(//div[contains(@class, "order-buttons")]'
        '//div[contains(@class, "order-btn-group")])[1]'
        '/div[2]'
    )

    DRIVER_PHOTO = (
        By.CSS_SELECTOR,
        ".order-btn-group:first-child "
        ".order-button img"
    )

    DRIVER_RATING = (
        By.CSS_SELECTOR,
        ".order-btn-group:first-child "
        ".order-btn-rating"
    )

    ORDER_DETAILS = (
        By.CSS_SELECTOR,
        ".order-details.shown"
    )

    ORDER_DETAIL_VALUE_TEMPLATE = (
        By.XPATH,
        '//div[contains(@class, "order-details-row")]'
        '[.//div[contains(@class, "o-d-sh") '
        'and normalize-space()="{label}"]]'
        '//div[contains(@class, "o-d-h")]'
    )

    ORDER_PRICE = (
        By.XPATH,
        '//div[contains(@class, "order-details-row")]'
        '[.//div[contains(@class, "o-d-h") '
        'and normalize-space()="Еще про поездку"]]'
        '//div[contains(@class, "o-d-sh")]'
    )

    def is_search_car_window_displayed(self):
        return self.is_displayed(
            self.ORDER_WINDOW
        )

    def wait_for_search_state(self):
        return self.wait_for_text(
            self.ORDER_HEADER,
            "Поиск машины",
            timeout=10,
            poll_frequency=0.1
        )

    def get_order_header_text(self):
        return self.get_text(
            self.ORDER_HEADER
        )

    def is_search_timer_displayed(self):
        header_text = self.get_order_header_text()

        return (
            re.search(
                r"\d{2}:\d{2}",
                header_text
            )
            is not None
        )

    def is_cancel_button_displayed(self):
        return self.is_displayed(
            self.CANCEL_BUTTON_TEXT
        )

    def is_details_button_displayed(self):
        return self.is_displayed(
            self.DETAILS_BUTTON_TEXT
        )

    def wait_for_completed_order(self):
        return self.wait_for_text(
            self.ORDER_HEADER_TITLE,
            "приедет",
            timeout=60
        )

    def get_completed_order_title(self):
        return self.get_text(
            self.ORDER_HEADER_TITLE
        )

    def is_car_number_displayed(self):
        car_number = self.get_text(
            self.CAR_NUMBER
        )

        return car_number.strip() != ""

    def is_car_image_displayed(self):
        return self.is_displayed(
            self.CAR_IMAGE
        )

    def is_driver_name_displayed(self):
        driver_name = self.get_text(
            self.DRIVER_NAME
        )

        return driver_name.strip() != ""

    def is_driver_photo_displayed(self):
        return self.is_displayed(
            self.DRIVER_PHOTO
        )

    def is_driver_rating_displayed(self):
        rating = self.get_text(
            self.DRIVER_RATING
        )

        return rating.strip() != ""

    def click_details_button(self):
        self.click(
            self.DETAILS_BUTTON
        )

        self.wait_for_visible(
            self.ORDER_DETAILS
        )

    def get_order_detail_value(self, label):
        detail_value_locator = self.format_locator(
            self.ORDER_DETAIL_VALUE_TEMPLATE,
            label=label
        )

        return self.get_text(
            detail_value_locator
        )

    def get_order_price(self):
        price_text = self.get_text(
            self.ORDER_PRICE
        )

        digits = re.findall(
            r"\d+",
            price_text
        )

        return "".join(digits)

    def click_cancel_button(self):
        self.click(
            self.CANCEL_BUTTON
        )

    def is_order_window_closed(self):
        return self.wait_for_invisible(
            self.ORDER_WINDOW
        )