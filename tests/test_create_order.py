import pytest
import allure
from helpers import create_order
from data import generate_order_payload, StatusCodes, OrderColors

@allure.epic("Заказы")
@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с различными цветами")
    @pytest.mark.parametrize("colors", [
        [OrderColors.BLACK],
        [OrderColors.GREY],
        [OrderColors.BLACK, OrderColors.GREY],
        []
    ])
    def test_create_order_with_colors(self, colors):
        payload = generate_order_payload(colors)

        with allure.step(f"Отправка запроса на создание заказа с цветами: {colors}"):
            response = create_order(payload)

        with allure.step("Проверка кода ответа и наличия track в ответе"):
            assert response.status_code == StatusCodes.CREATED
            assert "track" in response.json()