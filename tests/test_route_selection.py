import allure

from data import ADDRESS_1, ADDRESS_2


@allure.epic("Яндекс Маршруты")
@allure.feature("Выбор маршрута")
class TestRouteSelection:
    @allure.title(
        "Для разных адресов отображается блок выбора маршрута"
    )
    def test_route_selection_block_is_displayed_for_different_addresses(
        self, main_page
    ):
        main_page.set_route(ADDRESS_1, ADDRESS_2)

        assert main_page.is_route_selection_block_displayed()

    @allure.title(
        "Для одинаковых адресов отображается бесплатный маршрут "
        "с нулевым временем"
    )
    def test_route_selection_block_for_same_addresses(
        self, main_page
    ):
        main_page.set_route(ADDRESS_1, ADDRESS_1)

        assert main_page.is_route_selection_block_displayed()
        assert main_page.get_route_result_text() == "Авто Бесплатно"
        assert main_page.get_route_duration() == "В пути 0 мин."