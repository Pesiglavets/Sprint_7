import pytest
import requests
import allure
from ..helpers import create_courier_and_return_id, delete_courier, BASE_URL


class TestCourierDeletion:
    
    @allure.title("Тест успешного удаления курьера")
    @allure.description("Проверка, что успешный запрос возвращает {'ok': true}")
    def test_delete_courier_success(self):
        courier_id, login, password = create_courier_and_return_id()
        assert courier_id is not None
        response = delete_courier(courier_id)
        
        assert response.status_code == 200
        assert response.json() == {"ok": True}
    
    @allure.title("Тест удаления курьера без ID")
    @allure.description("Проверка ошибки при запросе без ID")
    def test_delete_courier_without_id_fails(self):
        response = delete_courier("")
        
        assert response.status_code == 400
        assert "Недостаточно данных" in response.json()["message"]
    
    @allure.title("Тест удаления несуществующего курьера")
    @allure.description("Проверка ошибки при запросе с несуществующим ID")
    def test_delete_nonexistent_courier_fails(self):
        courier_id, login, password = create_courier_and_return_id()
        assert courier_id is not None
        delete_courier(courier_id)
        response = delete_courier(courier_id)
        
        assert response.status_code == 404
        assert "Курьера с таким id нет" in response.json()["message"]