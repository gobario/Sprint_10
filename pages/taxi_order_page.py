import re

from selenium.webdriver.common.by import By

from data import LAPTOP_TABLE_REQUIREMENT
from pages.base_page import BasePage
from pages.taxi_search_page import TaxiSearchPage


class TaxiOrderPage(BasePage):
    TARIFF_PICKER = (
        By.CSS_SELECTOR,
        ".tariff-picker.shown"
    )

    TARIFF_CARDS = (
        By.CSS_SELECTOR,
        ".tcard"
    )

    ACTIVE_TARIFF_CARD = (
        By.CSS_SELECTOR,
        ".tcard.active"
    )

    ACTIVE_TARIFF_PRICE = (
        By.CSS_SELECTOR,
        ".tcard.active .tcard-price"
    )

    TARIFF_TITLES = (
        By.CSS_SELECTOR,
        ".tcard-title"
    )

    ACTIVE_TARIFF_INFO_BUTTON = (
        By.CSS_SELECTOR,
        ".tcard.active .tcard-i"
    )

    PHONE_BUTTON = (
        By.CSS_SELECTOR,
        ".np-button"
    )

    PAYMENT_BUTTON = (
        By.CSS_SELECTOR,
        ".pp-button"
    )

    COMMENT_INPUT = (
        By.ID,
        "comment"
    )

    REQUIREMENTS_BLOCK = (
        By.CSS_SELECTOR,
        ".reqs"
    )

    ORDER_BUTTON = (
        By.CSS_SELECTOR,
        ".smart-button"
    )

    LAPTOP_TABLE_CHECKBOX = (
        By.XPATH,
        '//div[contains(@class, "r-sw-container")]'
        '[.//div[contains(@class, "r-sw-label") '
        f'and normalize-space()="{LAPTOP_TABLE_REQUIREMENT}"]]'
        '//input[@type="checkbox"]'
    )

    LAPTOP_TABLE_SLIDER = (
        By.XPATH,
        '//div[contains(@class, "r-sw-container")]'
        '[.//div[contains(@class, "r-sw-label") '
        f'and normalize-space()="{LAPTOP_TABLE_REQUIREMENT}"]]'
        '//*[contains(@class, "slider")]'
    )

    TARIFF_CARD_TEMPLATE = (
        By.CSS_SELECTOR,
        ".tcard:nth-child({index})"
    )

    TARIFF_BY_NAME_TEMPLATE = (
        By.XPATH,
        '//div[contains(@class, "tcard")]'
        '[.//*[contains(@class, "tcard-title") '
        'and normalize-space()="{tariff_name}"]]'
    )

    TOOLTIP_DESCRIPTION_TEMPLATE = (
        By.CSS_SELECTOR,
        '#{tooltip_id}'
        '[data-id="tooltip"] .i-dPrefix'
    )

    def is_tariff_picker_displayed(self):
        return self.is_displayed(
            self.TARIFF_PICKER
        )

    def get_tariff_names(self):
        tariff_titles = self.wait_for_all_present(
            self.TARIFF_TITLES
        )

        return [
            tariff.text
            for tariff in tariff_titles
        ]

    def get_active_tariffs_count(self):
        return self.get_elements_count(
            self.ACTIVE_TARIFF_CARD
        )

    def get_tariff_descriptions(self):
        tariff_count = self.get_elements_count(
            self.TARIFF_CARDS
        )

        descriptions = []

        for index in range(1, tariff_count + 1):
            card_locator = self.format_locator(
                self.TARIFF_CARD_TEMPLATE,
                index=index
            )

            self.click(
                card_locator
            )

            self.wait_for_class(
                card_locator,
                "active"
            )

            tooltip_id = self.get_attribute(
                self.ACTIVE_TARIFF_INFO_BUTTON,
                "data-for"
            )

            self.move_mouse_by_offset(
                100,
                100
            )

            self.hover(
                self.ACTIVE_TARIFF_INFO_BUTTON
            )

            tooltip_locator = self.format_locator(
                self.TOOLTIP_DESCRIPTION_TEMPLATE,
                tooltip_id=tooltip_id
            )

            descriptions.append(
                self.get_text(
                    tooltip_locator
                )
            )

        return descriptions

    def is_phone_field_displayed(self):
        return self.is_displayed(
            self.PHONE_BUTTON
        )

    def is_payment_field_displayed(self):
        return self.is_displayed(
            self.PAYMENT_BUTTON
        )

    def is_comment_field_displayed(self):
        return self.is_displayed(
            self.COMMENT_INPUT
        )

    def is_requirements_block_displayed(self):
        return self.is_displayed(
            self.REQUIREMENTS_BLOCK
        )

    def is_order_button_displayed(self):
        return self.is_displayed(
            self.ORDER_BUTTON
        )

    def select_tariff(self, tariff_name):
        tariff_locator = self.format_locator(
            self.TARIFF_BY_NAME_TEMPLATE,
            tariff_name=tariff_name
        )

        self.click(
            tariff_locator
        )

        self.wait_for_class(
            tariff_locator,
            "active"
        )

    def get_active_tariff_price(self):
        price_text = self.get_text(
            self.ACTIVE_TARIFF_PRICE
        )

        digits = re.findall(
            r"\d+",
            price_text
        )

        return "".join(digits)

    def enable_laptop_table(self):
        if not self.is_selected(
            self.LAPTOP_TABLE_CHECKBOX
        ):
            self.click(
                self.LAPTOP_TABLE_SLIDER
            )

        self.wait_for_selected(
            self.LAPTOP_TABLE_CHECKBOX
        )

    def click_order_button(self):
        self.click(
            self.ORDER_BUTTON
        )

        return self.create_page(
            TaxiSearchPage
        )