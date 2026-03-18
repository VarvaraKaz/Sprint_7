import random
import string


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_payload(**overrides):
    payload = {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string()
    }
    payload.update(overrides)
    return payload

class ErrorMessages:
    INSUFFICIENT_DATA_CREATE = "Недостаточно данных для создания учетной записи"
    COURIER_ALREADY_EXISTS = "Этот логин уже используется. Попробуйте другой."
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
    INSUFFICIENT_DATA_LOGIN = "Недостаточно данных для входа"

class StatusCodes:
    OK = 200
    CREATED = 201
    BAD_REQUEST = 400
    NOT_FOUND = 404
    CONFLICT = 409

class OrderColors:
    BLACK = "BLACK"
    GREY = "GREY"

def generate_order_payload(colors=None):
    if colors is None:
        colors = []

    return {
        "firstName": generate_random_string(),
        "lastName": generate_random_string(),
        "address": generate_random_string(),
        "metroStation": 1,
        "phone": "+79991112233",
        "rentTime": 1,
        "deliveryDate": "2026-03-20",
        "comment": "Test order",
        "color": colors
    }