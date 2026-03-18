import allure
from helpers import get_orders
from data import StatusCodes

@allure.epic("Заказы")
@allure.feature("Список заказов")
class TestGetOrders:

    @allure.title("Получение списка заказов")
    def test_get_orders_list(self):
        with allure.step("Отправка запроса на получение списка заказов"):
            response = get_orders()

        with allure.step("Проверка кода ответа"):
            assert response.status_code == StatusCodes.OK

        with allure.step("Проверка структуры ответа и наличия списка заказов"):
            data = response.json()
            assert "orders" in data
            assert isinstance(data["orders"], list)