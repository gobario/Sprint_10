import re

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TaxiSearchPage:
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

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_search_car_window_displayed(self):
        order_window = self.wait.until(
            EC.visibility_of_element_located(
                self.ORDER_WINDOW
            )
        )

        return order_window.is_displayed()

    def wait_for_search_state(self):
        search_wait = WebDriverWait(
            self.driver,
            10,
            poll_frequency=0.1
        )

        return search_wait.until(
            lambda driver: (
                "Поиск машины"
                in driver.find_element(
                    *self.ORDER_HEADER
                ).text
            )
        )

    def get_order_header_text(self):
        header = self.wait.until(
            EC.visibility_of_element_located(
                self.ORDER_HEADER
            )
        )

        return header.text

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
        cancel_button = self.wait.until(
            EC.visibility_of_element_located(
                self.CANCEL_BUTTON_TEXT
            )
        )

        return cancel_button.is_displayed()

    def is_details_button_displayed(self):
        details_button = self.wait.until(
            EC.visibility_of_element_located(
                self.DETAILS_BUTTON_TEXT
            )
        )

        return details_button.is_displayed()

    def wait_for_completed_order(self):
        completed_order_wait = WebDriverWait(
            self.driver,
            60
        )

        return completed_order_wait.until(
            lambda driver: (
                "приедет"
                in driver.find_element(
                    *self.ORDER_HEADER_TITLE
                ).text
            )
        )

    def get_completed_order_title(self):
        title = self.wait.until(
            EC.visibility_of_element_located(
                self.ORDER_HEADER_TITLE
            )
        )

        return title.text

    def is_car_number_displayed(self):
        car_number = self.wait.until(
            EC.visibility_of_element_located(
                self.CAR_NUMBER
            )
        )

        return (
            car_number.is_displayed()
            and car_number.text.strip() != ""
        )

    def is_car_image_displayed(self):
        car_image = self.wait.until(
            EC.visibility_of_element_located(
                self.CAR_IMAGE
            )
        )

        return car_image.is_displayed()

    def is_driver_name_displayed(self):
        driver_name = self.wait.until(
            EC.visibility_of_element_located(
                self.DRIVER_NAME
            )
        )

        return (
            driver_name.is_displayed()
            and driver_name.text.strip() != ""
        )

    def is_driver_photo_displayed(self):
        driver_photo = self.wait.until(
            EC.visibility_of_element_located(
                self.DRIVER_PHOTO
            )
        )

        return driver_photo.is_displayed()

    def is_driver_rating_displayed(self):
        rating = self.wait.until(
            EC.visibility_of_element_located(
                self.DRIVER_RATING
            )
        )

        return (
            rating.is_displayed()
            and rating.text.strip() != ""
        )

    def click_details_button(self):
        details_button = self.wait.until(
            EC.element_to_be_clickable(
                self.DETAILS_BUTTON
            )
        )

        details_button.click()

        self.wait.until(
            EC.visibility_of_element_located(
                self.ORDER_DETAILS
            )
        )

    def get_order_detail_value(self, label):
        detail_value_locator = (
            By.XPATH,
            '//div[contains(@class, "order-details-row")]'
            '[.//div[contains(@class, "o-d-sh") '
            f'and normalize-space()="{label}"]]'
            '//div[contains(@class, "o-d-h")]'
        )

        detail_value = self.wait.until(
            EC.visibility_of_element_located(
                detail_value_locator
            )
        )

        return detail_value.text

    def get_order_price(self):
        price_locator = (
            By.XPATH,
            '//div[contains(@class, "order-details-row")]'
            '[.//div[contains(@class, "o-d-h") '
            'and normalize-space()="Еще про поездку"]]'
            '//div[contains(@class, "o-d-sh")]'
        )

        price = self.wait.until(
            EC.visibility_of_element_located(
                price_locator
            )
        )

        digits = re.findall(
            r"\d+",
            price.text
        )

        return "".join(digits)

    def click_cancel_button(self):
        cancel_button = self.wait.until(
            EC.element_to_be_clickable(
                self.CANCEL_BUTTON
            )
        )

        cancel_button.click()

    def is_order_window_closed(self):
        return self.wait.until(
            EC.invisibility_of_element_located(
                self.ORDER_WINDOW
            )
        )