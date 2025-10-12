import pytest
import requests
import allure
from ..helpers import generate_courier_data, register_new_courier, delete_courier, login_courier, BASE_URL



class TestCourierCreation:
    @allure.title("Тест создания курьера")
    @allure.description("Проверка успешного создания курьера")
    def test_create_courier_success(self):
        login, password, first_name = generate_courier_data()
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}

        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)

    @allure.title("Тест создания дубликата курьера")
    @allure.description("Проверка ошибки при создании курьера с существующим логином")
    def test_create_duplicate_courier_fails(self):
        login, password, first_name = register_new_courier()
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json()["message"]

        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)

    @allure.title("Тест создания курьера без обязательных полей")
    @allure.description("Проверка ошибки регистрации при отсутствии обязательных полей")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_field_fails(self, missing_field):
        login, password, first_name = generate_courier_data()
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        del payload[missing_field]
        
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        
        assert response.status_code == 400
        assert "Недостаточно данных" in response.json()["message"]