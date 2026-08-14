import re

from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import LAPTOP_TABLE_REQUIREMENT
from pages.taxi_search_page import TaxiSearchPage


class TaxiOrderPage:
    TARIFF_PICKER = (By.CSS_SELECTOR, ".tariff-picker.shown")

    TARIFF_CARDS = (By.CSS_SELECTOR, ".tcard")
    ACTIVE_TARIFF_CARD = (By.CSS_SELECTOR, ".tcard.active")
    ACTIVE_TARIFF_PRICE = (
        By.CSS_SELECTOR,
        ".tcard.active .tcard-price"
    )
    TARIFF_TITLES = (By.CSS_SELECTOR, ".tcard-title")
    ACTIVE_TARIFF_INFO_BUTTON = (
        By.CSS_SELECTOR,
        ".tcard.active .tcard-i"
    )

    PHONE_BUTTON = (By.CSS_SELECTOR, ".np-button")
    PAYMENT_BUTTON = (By.CSS_SELECTOR, ".pp-button")
    COMMENT_INPUT = (By.ID, "comment")
    REQUIREMENTS_BLOCK = (By.CSS_SELECTOR, ".reqs")

    ORDER_BUTTON = (By.CSS_SELECTOR, ".smart-button")

    LAPTOP_TABLE_CONTAINER = (
        By.XPATH,
        '//div[contains(@class, "r-sw-container")]'
        '[.//div[contains(@class, "r-sw-label") '
        f'and normalize-space()="{LAPTOP_TABLE_REQUIREMENT}"]]'
    )

    PHONE_INPUT = (By.ID, "phone")
    PHONE_NEXT_BUTTON = (
        By.XPATH,
        '//button[contains(text(), "Далее")]'
    )

    CODE_INPUT = (By.ID, "code")
    CODE_CONFIRM_BUTTON = (
        By.XPATH,
        '//button[contains(text(), "Подтвердить")]'
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def is_tariff_picker_displayed(self):
        tariff_picker = self.wait.until(
            EC.visibility_of_element_located(
                self.TARIFF_PICKER
            )
        )
        return tariff_picker.is_displayed()

    def get_tariff_names(self):
        tariff_titles = self.wait.until(
            EC.presence_of_all_elements_located(
                self.TARIFF_TITLES
            )
        )

        return [
            tariff.text
            for tariff in tariff_titles
        ]

    def get_active_tariffs_count(self):
        active_tariffs = self.driver.find_elements(
            *self.ACTIVE_TARIFF_CARD
        )
        return len(active_tariffs)

    def get_tariff_descriptions(self):
        tariff_cards = self.wait.until(
            EC.presence_of_all_elements_located(
                self.TARIFF_CARDS
            )
        )

        descriptions = []

        for index in range(len(tariff_cards)):
            card_locator = (
                By.CSS_SELECTOR,
                f".tcard:nth-child({index + 1})"
            )

            tariff_card = self.wait.until(
                EC.element_to_be_clickable(
                    card_locator
                )
            )
            tariff_card.click()

            self.wait.until(
                lambda driver: (
                    "active"
                    in driver.find_element(
                        *card_locator
                    ).get_attribute(
                        "class"
                    ).split()
                )
            )

            info_button = self.wait.until(
                EC.visibility_of_element_located(
                    self.ACTIVE_TARIFF_INFO_BUTTON
                )
            )

            tooltip_id = info_button.get_attribute(
                "data-for"
            )

            ActionChains(
                self.driver
            ).move_by_offset(
                100,
                100
            ).perform()

            info_button = self.wait.until(
                EC.visibility_of_element_located(
                    self.ACTIVE_TARIFF_INFO_BUTTON
                )
            )

            ActionChains(
                self.driver
            ).move_to_element(
                info_button
            ).perform()

            tooltip_locator = (
                By.CSS_SELECTOR,
                f'#{tooltip_id}'
                f'[data-id="tooltip"] .i-dPrefix'
            )

            description = self.wait.until(
                EC.visibility_of_element_located(
                    tooltip_locator
                )
            )

            descriptions.append(
                description.text
            )

        return descriptions

    def is_phone_field_displayed(self):
        phone_button = self.wait.until(
            EC.visibility_of_element_located(
                self.PHONE_BUTTON
            )
        )
        return phone_button.is_displayed()

    def is_payment_field_displayed(self):
        payment_button = self.wait.until(
            EC.visibility_of_element_located(
                self.PAYMENT_BUTTON
            )
        )
        return payment_button.is_displayed()

    def is_comment_field_displayed(self):
        comment_input = self.wait.until(
            EC.visibility_of_element_located(
                self.COMMENT_INPUT
            )
        )
        return comment_input.is_displayed()

    def is_requirements_block_displayed(self):
        requirements = self.wait.until(
            EC.visibility_of_element_located(
                self.REQUIREMENTS_BLOCK
            )
        )
        return requirements.is_displayed()

    def is_order_button_displayed(self):
        order_button = self.wait.until(
            EC.visibility_of_element_located(
                self.ORDER_BUTTON
            )
        )
        return order_button.is_displayed()

    def select_tariff(self, tariff_name):
        tariff_locator = (
            By.XPATH,
            f'//div[contains(@class, "tcard")]'
            f'[.//*[contains(@class, "tcard-title") '
            f'and normalize-space()="{tariff_name}"]]'
        )

        tariff = self.wait.until(
            EC.element_to_be_clickable(
                tariff_locator
            )
        )
        tariff.click()

        self.wait.until(
            lambda driver: (
                "active"
                in driver.find_element(
                    *tariff_locator
                ).get_attribute(
                    "class"
                ).split()
            )
        )

    def get_active_tariff_price(self):
        price = self.wait.until(
            EC.visibility_of_element_located(
                self.ACTIVE_TARIFF_PRICE
            )
        )

        digits = re.findall(
            r"\d+",
            price.text
        )

        return "".join(digits)

    def enable_laptop_table(self):
        requirement = self.wait.until(
            EC.visibility_of_element_located(
                self.LAPTOP_TABLE_CONTAINER
            )
        )

        checkbox = requirement.find_element(
            By.CSS_SELECTOR,
            'input[type="checkbox"]'
        )

        if not checkbox.is_selected():
            slider = requirement.find_element(
                By.CSS_SELECTOR,
                ".slider"
            )
            slider.click()

        self.wait.until(
            lambda driver: (
                driver.find_element(
                    *self.LAPTOP_TABLE_CONTAINER
                ).find_element(
                    By.CSS_SELECTOR,
                    'input[type="checkbox"]'
                ).is_selected()
            )
        )

    def click_order_button(self):
        button = self.wait.until(
            EC.element_to_be_clickable(
                self.ORDER_BUTTON
            )
        )
        button.click()

        return TaxiSearchPage(self.driver)

    def enter_phone(self, phone):
        phone_input = self.wait.until(
            EC.visibility_of_element_located(
                self.PHONE_INPUT
            )
        )

        phone_input.clear()
        phone_input.send_keys(phone)

        next_button = self.wait.until(
            EC.element_to_be_clickable(
                self.PHONE_NEXT_BUTTON
            )
        )
        next_button.click()

    def enter_sms_code(self, code):
        code_input = self.wait.until(
            EC.visibility_of_element_located(
                self.CODE_INPUT
            )
        )

        code_input.clear()
        code_input.send_keys(code)

        confirm_button = self.wait.until(
            EC.element_to_be_clickable(
                self.CODE_CONFIRM_BUTTON
            )
        )
        confirm_button.click()