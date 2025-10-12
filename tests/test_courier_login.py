import pytest
import requests
import allure
from ..helpers import register_new_courier, login_courier, delete_courier, BASE_URL



class TestCourierLogin:
    
    @allure.title("Тест успешной авторизации курьера")
    @allure.description("Проверка, что курьер может авторизоваться с валидными данными")
    def test_login_courier_success(self):
        login, password, first_name = register_new_courier()
        response = login_courier(login, password)
        
        assert response.status_code == 200
        assert "id" in response.json()

        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)
    
    @allure.title("Тест авторизации без обязательных полей")
    @allure.description("Проверка ошибки авторизации при отсутствии обязательных полей")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_with_required_fields_success(self, missing_field):
        login, password, first_name = register_new_courier()
        payload = {
            "login": login,
            "password": password
        }
        payload[missing_field] = ""
        
        response = requests.post(f'{BASE_URL}/courier/login', data=payload)
        
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.json()["message"]
        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)
    
    @allure.title("Тест авторизации с неверным логином")
    @allure.description("Проверка ошибки при неправильно указанном логине")
    def test_login_with_wrong_login_fails(self):
        login, password, first_name = register_new_courier()
        wrong_login = login + "_wrong"
        response = login_courier(wrong_login, password)
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json()["message"]
        
        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)
    
    @allure.title("Тест авторизации с неверным паролем")
    @allure.description("Проверка ошибки при неправильно указанном пароле")
    def test_login_with_wrong_password_fails(self):
        login, password, first_name = register_new_courier()
        wrong_password = password + "_wrong"
        response = login_courier(login, wrong_password)
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json()["message"]

        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)

    @allure.title("Тест авторизации несуществующего курьера")
    @allure.description("Проверка ошибки при авторизации под несуществующим пользователем")
    def test_login_nonexistent_courier_fails(self):
        login, password, first_name = register_new_courier()
        fake_login  = login + "_fake"

        fake_password = password + "_fake"
        
        response = login_courier(fake_login, fake_password)
        
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.json()["message"]

        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            delete_courier(courier_id)
    