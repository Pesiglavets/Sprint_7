import pytest
import allure
from ..helpers import get_orders_list, BASE_URL

class TestOrdersList:
    
    @allure.title("Тест получения списка заказов")
    @allure.description("Проверка, что в теле ответа возвращается список заказов")
    def test_get_orders_list_returns_list(self):
        """Проверка, что API возвращает список заказов"""
        response = get_orders_list()
        
        # Проверяем успешный статус код
        assert response.status_code == 200
        
        # Проверяем, что тело ответа содержит список заказов
        response_data = response.json()
        
        # Проверяем структуру ответа
        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)