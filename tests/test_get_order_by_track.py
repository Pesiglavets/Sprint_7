import pytest
import requests
import allure
from ..helpers import create_order, get_order_by_track, generate_tracking_number, BASE_URL

class TestGetOrderByTrack:
    
    @allure.title("Тест успешного получения заказа по номеру")
    @allure.description("Проверка, что успешный запрос возвращает объект с заказом")
    def test_get_order_by_track_success(self):

        order_response = create_order()
        assert order_response.status_code == 201
        order_track = order_response.json()["track"]

        response = get_order_by_track(order_track)

        assert response.status_code == 200
        
        response_data = response.json()
        assert "order" in response_data
        
        order = response_data["order"]
        assert "id" in order
        assert "track" in order
        assert order["track"] == order_track
    
    @allure.title("Тест получения заказа без номера")
    @allure.description("Проверка ошибки при запросе без номера заказа")
    def test_get_order_without_track_fails(self):

        response = get_order_by_track(None)

        assert response.status_code == 400
        assert "Недостаточно данных" in response.json()["message"]
    
    @allure.title("Тест получения несуществующего заказа")
    @allure.description("Проверка ошибки при запросе с несуществующим номером заказа")
    def test_get_nonexistent_order_fails(self):

        nonexistent_track = generate_tracking_number()

        response = get_order_by_track(nonexistent_track)
        
        assert response.status_code == 404
        assert "Заказ не найден" in response.json()["message"]