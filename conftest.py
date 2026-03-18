import pytest
from helpers import create_courier, login_courier, delete_courier
from data import generate_courier_payload


@pytest.fixture
def new_courier():
    payload = generate_courier_payload()

    create_response = create_courier(payload)

    courier_id = None

    if create_response.status_code == 201:
        login_payload = {
            "login": payload["login"],
            "password": payload["password"]
        }

        login_response = login_courier(login_payload)
        courier_id = login_response.json().get("id")

    yield payload, courier_id

    if courier_id:
        delete_courier(courier_id)