import allure
import pytest

from data import (
    ADDRESS_1,
    ADDRESS_2,
    DEFAULT_PAYMENT_METHOD,
    FULL_FLOW_TARIFF,
    TAXI_TARIFFS,
    TAXI_TARIFF_DESCRIPTIONS,
    WORK_TARIFF,
)


@allure.epic("Яндекс Маршруты")
@allure.feature("Заказ такси")
class TestTaxiOrder:
    @allure.title(
        "Форма заказа такси содержит 6 тарифов и один активный"
    )
    def test_taxi_order_form_has_six_tariffs_and_one_active(
        self, taxi_order_page
    ):
        assert taxi_order_page.is_tariff_picker_displayed()
        assert taxi_order_page.get_tariff_names() == TAXI_TARIFFS
        assert taxi_order_page.get_active_tariffs_count() == 1

    @allure.title(
        "Описания тарифов такси соответствуют требованиям"
    )
    @pytest.mark.xfail(
        reason="Описание тарифа Сонный не соответствует ТЗ"
    )
    def test_taxi_tariff_descriptions(
        self, taxi_order_page
    ):
        assert (
            taxi_order_page.get_tariff_descriptions()
            == TAXI_TARIFF_DESCRIPTIONS
        )

    @allure.title(
        "Форма заказа такси содержит обязательные поля"
    )
    def test_taxi_order_form_has_required_fields(
        self, taxi_order_page
    ):
        assert taxi_order_page.is_phone_field_displayed()
        assert taxi_order_page.is_payment_field_displayed()
        assert taxi_order_page.is_comment_field_displayed()
        assert taxi_order_page.is_requirements_block_displayed()
        assert taxi_order_page.is_order_button_displayed()

    @allure.title(
        "В тарифе Рабочий доступен столик для ноутбука"
    )
    @pytest.mark.xfail(
        reason=(
            "Чекбокс Столик для ноутбука отсутствует "
            "в тарифе Рабочий"
        )
    )
    def test_work_tariff_has_laptop_table(
        self, taxi_order_page
    ):
        taxi_order_page.select_tariff(WORK_TARIFF)
        taxi_order_page.enable_laptop_table()

    @allure.title(
        "После заказа открывается окно поиска машины"
    )
    def test_taxi_order_search_car_window(
        self, taxi_order_page
    ):
        taxi_order_page.select_tariff(FULL_FLOW_TARIFF)
        taxi_order_page.enable_laptop_table()

        taxi_search_page = (
            taxi_order_page.click_order_button()
        )

        assert taxi_search_page.is_search_car_window_displayed()

        taxi_search_page.wait_for_search_state()

        assert (
            "Поиск машины"
            in taxi_search_page.get_order_header_text()
        )
        assert taxi_search_page.is_search_timer_displayed()
        assert taxi_search_page.is_cancel_button_displayed()
        assert taxi_search_page.is_details_button_displayed()

    @allure.title(
        "Пользователь может оформить, проверить детали "
        "и отменить заказ такси"
    )
    def test_taxi_order_full_flow(
        self, taxi_order_page
    ):
        taxi_order_page.select_tariff(FULL_FLOW_TARIFF)
        taxi_order_page.enable_laptop_table()

        expected_price = (
            taxi_order_page.get_active_tariff_price()
        )

        taxi_search_page = (
            taxi_order_page.click_order_button()
        )

        assert taxi_search_page.is_search_car_window_displayed()

        taxi_search_page.wait_for_search_state()

        assert (
            "Поиск машины"
            in taxi_search_page.get_order_header_text()
        )
        assert taxi_search_page.is_search_timer_displayed()

        taxi_search_page.wait_for_completed_order()

        assert (
            "приедет"
            in taxi_search_page.get_completed_order_title()
        )
        assert taxi_search_page.is_car_number_displayed()
        assert taxi_search_page.is_car_image_displayed()
        assert taxi_search_page.is_driver_name_displayed()
        assert taxi_search_page.is_driver_photo_displayed()
        assert taxi_search_page.is_driver_rating_displayed()
        assert taxi_search_page.is_cancel_button_displayed()
        assert taxi_search_page.is_details_button_displayed()

        taxi_search_page.click_details_button()

        assert (
            taxi_search_page.get_order_detail_value(
                "Адрес подачи"
            )
            == ADDRESS_1
        )

        assert (
            taxi_search_page.get_order_detail_value(
                "Адрес назначения"
            )
            == ADDRESS_2
        )

        assert (
            taxi_search_page.get_order_detail_value(
                "Способ оплаты"
            )
            == DEFAULT_PAYMENT_METHOD
        )

        assert (
            taxi_search_page.get_order_price()
            == expected_price
        )

        taxi_search_page.click_cancel_button()

        assert taxi_search_page.is_order_window_closed()