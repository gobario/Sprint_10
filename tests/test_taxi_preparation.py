import allure

from data import ADDRESS_1, ADDRESS_2


@allure.epic("Яндекс Маршруты")
@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:
    @allure.title(
        "Переключение между Оптимальным и Быстрым маршрутами "
        "меняет активный режим и параметры маршрута"
    )
    def test_switching_between_optimal_and_fast_modes(
        self, main_page
    ):
        main_page.set_route(ADDRESS_1, ADDRESS_2)

        main_page.select_optimal_mode()
        optimal_result = main_page.get_route_result_text()
        optimal_duration = main_page.get_route_duration()

        assert main_page.is_optimal_mode_active()

        main_page.select_fast_mode()
        fast_result = main_page.get_route_result_text()
        fast_duration = main_page.get_route_duration()

        assert main_page.is_fast_mode_active()
        assert optimal_result != fast_result
        assert optimal_duration
        assert fast_duration

    @allure.title(
        "Режим Свой активирует все типы передвижения"
    )
    def test_custom_mode_activates_transport_types(
        self, main_page
    ):
        main_page.set_route(ADDRESS_1, ADDRESS_2)

        main_page.select_custom_mode()

        assert main_page.is_custom_mode_active()
        assert main_page.get_transport_types_count() == 6

    @allure.title(
        "В режиме Быстрый активна кнопка Вызвать такси"
    )
    def test_fast_mode_has_enabled_call_taxi_button(
        self, main_page
    ):
        main_page.set_route(ADDRESS_1, ADDRESS_2)

        main_page.select_fast_mode()

        assert main_page.is_fast_mode_active()
        assert main_page.is_call_taxi_button_enabled()

    @allure.title(
        "Для Драйва в режиме Свой активна кнопка Забронировать"
    )
    def test_custom_drive_mode_has_enabled_book_button(
        self, main_page
    ):
        main_page.set_route(ADDRESS_1, ADDRESS_2)

        main_page.select_custom_mode()
        main_page.select_drive_type()

        assert main_page.is_custom_mode_active()
        assert main_page.is_drive_type_active()
        assert main_page.is_book_button_enabled()