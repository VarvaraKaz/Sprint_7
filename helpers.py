import requests
from urls import BASE_URL, CREATE_COURIER, LOGIN_COURIER, DELETE_COURIER, ORDER_CREATE, ORDER_LIST


def create_courier(payload):
    return requests.post(BASE_URL + CREATE_COURIER, data=payload)


def login_courier(payload):
    return requests.post(BASE_URL + LOGIN_COURIER, data=payload)


def delete_courier(courier_id):
    return requests.delete(BASE_URL + DELETE_COURIER + str(courier_id))

def create_order(payload):
    return requests.post(BASE_URL + ORDER_CREATE, json=payload)

def get_orders():
    return requests.get(BASE_URL + ORDER_LIST)