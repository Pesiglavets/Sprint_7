import pytest
import requests
import allure
from ..helpers import generate_courier_data, BASE_URL

login, password, first_name = generate_courier_data()

class TestCourierCreation:
    @allure.title("Тест создания курьера")
    @allure.description("Проверка успешного создания курьера")
    def test_create_courier_success(self):
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        
        assert response.status_code == 201
        assert response.json() == {"ok": True}

        
    @allure.title("Тест создания дубликата курьера")
    @allure.description("Проверка ошибки при создании курьера с существующим логином")
    def test_create_duplicate_courier_fails(self):
        
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.json()["message"]

    @allure.title("Тест создания курьера без обязательных полей")
    @allure.description("Проверка ошибки регистрации при отсутствии обязательных полей")
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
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