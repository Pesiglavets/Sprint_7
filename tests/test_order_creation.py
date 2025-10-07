import pytest
import requests
import allure
from ..helpers import create_order, BASE_URL

class TestOrderCreation:
    
    @allure.title("Тест создания заказа с разными вариантами цветов")
    @allure.description("Проверка создания заказа с различными комбинациями цветов")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"], 
        ["BLACK", "GREY"],
        []
    ], ids=[
        "BLACK color",
        "GREY color", 
        "Both colors",
        "No color"
    ])
    def test_create_order_with_different_colors(self, color):
        response = create_order(color)
        
        # Проверяем успешное создание заказа
        assert response.status_code == 201
        
        # Проверяем, что тело ответа содержит track
        response_data = response.json()
        assert "track" in response_data