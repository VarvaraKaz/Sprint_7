import allure
from helpers import login_courier
from data import generate_courier_payload, ErrorMessages, StatusCodes

@allure.epic("Курьер")
@allure.feature("Авторизация курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    def test_login_success(self, new_courier):
        payload, _ = new_courier

        login_payload = {
            "login": payload["login"],
            "password": payload["password"]
        }

        with allure.step("Отправка запроса на логин курьера"):
            response = login_courier(login_payload)

        with allure.step("Проверка кода ответа и наличия id"):
            assert response.status_code == StatusCodes.OK
            assert "id" in response.json()

    @allure.title("Ошибка при неправильном пароле")
    def test_login_wrong_password(self, new_courier):
        payload, _ = new_courier

        login_payload = {
            "login": payload["login"],
            "password": "wrongpassword"
        }

        with allure.step("Отправка запроса на логин с неправильным паролем"):
            response = login_courier(login_payload)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == StatusCodes.NOT_FOUND
            assert ErrorMessages.ACCOUNT_NOT_FOUND in response.text

    @allure.title("Ошибка при неправильном логине")
    def test_login_wrong_login(self, new_courier):
        payload, _ = new_courier

        login_payload = {
            "login": "wronglogin",
            "password": payload["password"]
        }

        with allure.step("Отправка запроса на логин с неправильным логином"):
            response = login_courier(login_payload)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == StatusCodes.NOT_FOUND
            assert ErrorMessages.ACCOUNT_NOT_FOUND in response.text

    @allure.title("Ошибка при отсутствии логина")
    def test_login_missing_login(self):
        payload = generate_courier_payload()
        payload.pop("login")

        with allure.step("Отправка запроса без логина"):
            response = login_courier(payload)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == StatusCodes.BAD_REQUEST
            assert ErrorMessages.INSUFFICIENT_DATA_LOGIN in response.text

    @allure.title("Ошибка при отсутствии пароля")
    def test_login_missing_password(self):
        payload = generate_courier_payload()
        payload.pop("password")

        with allure.step("Отправка запроса без пароля"):
            response = login_courier(payload)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == StatusCodes.BAD_REQUEST
            assert ErrorMessages.INSUFFICIENT_DATA_LOGIN in response.text

    @allure.title("Ошибка при попытке логина несуществующего пользователя")
    def test_login_nonexistent_user(self):
        payload = generate_courier_payload()

        login_payload = {
            "login": payload["login"],
            "password": payload["password"]
        }

        with allure.step("Отправка запроса на логин несуществующего пользователя"):
            response = login_courier(login_payload)

        with allure.step("Проверка кода ответа и сообщения об ошибке"):
            assert response.status_code == StatusCodes.NOT_FOUND
            assert ErrorMessages.ACCOUNT_NOT_FOUND in response.text