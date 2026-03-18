import allure
from helpers import create_courier
from data import generate_courier_payload, ErrorMessages, StatusCodes

@allure.epic("Курьер")
@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        payload = generate_courier_payload()

        with allure.step("Отправка запроса на создание курьера"):
            response = create_courier(payload)

        with allure.step("Проверка кода ответа и тела"):
            assert response.status_code == StatusCodes.CREATED
            assert response.json() == {"ok": True}

    @allure.title("Создание дубликата курьера должно вернуть ошибку")
    def test_create_duplicate_courier(self):
        payload = generate_courier_payload()

        with allure.step("Создание первого курьера"):
            create_courier(payload)
        with allure.step("Создание второго курьера с тем же логином"):
            response = create_courier(payload)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == StatusCodes.CONFLICT
            assert ErrorMessages.COURIER_ALREADY_EXISTS in response.text

    @allure.title("Создание курьера без пароля должно вернуть ошибку")
    def test_create_courier_without_password(self):
        payload = generate_courier_payload()
        payload.pop("password")

        with allure.step("Отправка запроса без пароля"):
            response = create_courier(payload)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == StatusCodes.BAD_REQUEST
            assert ErrorMessages.INSUFFICIENT_DATA_CREATE in response.text

    @allure.title("Создание курьера без логина должно вернуть ошибку")
    def test_create_courier_without_login(self):
        payload = generate_courier_payload()
        payload.pop("login")

        with allure.step("Отправка запроса без логина"):
            response = create_courier(payload)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == StatusCodes.BAD_REQUEST
            assert ErrorMessages.INSUFFICIENT_DATA_CREATE in response.text