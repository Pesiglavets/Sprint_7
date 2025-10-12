import pytest
import requests
import allure
from ..helpers import create_courier_and_return_id, create_order, accept_order, delete_courier, login_courier, BASE_URL

class TestOrderAcceptance:
    
    @allure.title("Тест успешного принятия заказа")
    @allure.description("Проверка, что успешный запрос возвращает {'ok': true}")
    def test_accept_order_success(self):

        courier_id, login, password = create_courier_and_return_id()
        assert courier_id is not None
        
        order_response = create_order()
        assert order_response.status_code == 201
        order_track = order_response.json()["track"]
        
        order_info_response = requests.get(f'{BASE_URL}/orders/track', params={"t": order_track})
        assert order_info_response.status_code == 200
        order_id = order_info_response.json()["order"]["id"]
        
        response = accept_order(order_id, courier_id)
        
        assert response.status_code == 200
        assert response.json() == {"ok": True}

        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)
    
    @allure.title("Тест принятия заказа без ID курьера")
    @allure.description("Проверка ошибки при отсутствии ID курьера")
    def test_accept_order_without_courier_id_fails(self):

        order_response = create_order()
        assert order_response.status_code == 201
        order_track = order_response.json()["track"]

        order_info_response = requests.get(f'{BASE_URL}/orders/track', params={"t": order_track})
        assert order_info_response.status_code == 200
        order_id = order_info_response.json()["order"]["id"]

        response = requests.put(f'{BASE_URL}/orders/accept/{order_id}')

        assert response.status_code == 400
        assert "Недостаточно данных" in response.json()["message"]
    
    @allure.title("Тест принятия заказа с неверным ID курьера")
    @allure.description("Проверка ошибки при неверном ID курьера")
    def test_accept_order_with_invalid_courier_id_fails(self):

        order_response = create_order()
        assert order_response.status_code == 201
        order_track = order_response.json()["track"]

        order_info_response = requests.get(f'{BASE_URL}/orders/track', params={"t": order_track})
        assert order_info_response.status_code == 200
        order_id = order_info_response.json()["order"]["id"]

        invalid_courier_id = 999999
        response = accept_order(order_id, invalid_courier_id)

        assert response.status_code == 404
        assert "Курьера с таким id не существует" in response.json()["message"]
    
    @allure.title("Тест принятия заказа без ID заказа")
    @allure.description("Проверка ошибки при отсутствии ID заказа")
    def test_accept_order_without_order_id_fails(self):

        courier_id, login, password = create_courier_and_return_id()
        assert courier_id is not None
        
        response = requests.put(f'{BASE_URL}/orders/accept/?courierId={courier_id}')
        
        assert response.status_code == 400
        
        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)
    
    @allure.title("Тест принятия заказа с неверным ID заказа")
    @allure.description("Проверка ошибки при неверном ID заказа")
    def test_accept_order_with_invalid_order_id_fails(self):

        courier_id, login, password = create_courier_and_return_id()
        assert courier_id is not None
        
        invalid_order_id = 999999
        response = accept_order(invalid_order_id, courier_id)
        
        assert response.status_code == 404
        assert "Заказа с таким id не существует" in response.json()["message"]

        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)