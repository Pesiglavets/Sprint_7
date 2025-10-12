import pytest
import allure
from ..helpers import get_orders_list, BASE_URL

class TestOrdersList:
    
    @allure.title("Тест получения списка заказов")
    @allure.description("Проверка, что в теле ответа возвращается список заказов")
    def test_get_orders_list_returns_list(self):
        response = get_orders_list()
        
        assert response.status_code == 200
        
        response_data = response.json()
        
        assert "orders" in response_data
        assert isinstance(response_data["orders"], list)