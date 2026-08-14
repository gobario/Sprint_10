import allure

from data import ADDRESS_1, ADDRESS_2


@allure.epic("Яндекс Маршруты")
@allure.feature("Построение маршрута")
class TestRouteDrawing:
    @allure.title(
        "На карте отображаются точки начала и конца маршрута"
    )
    def test_two_route_points_are_displayed(self, main_page):
        main_page.set_route(ADDRESS_1, ADDRESS_2)

        assert main_page.get_route_points_count() == 2