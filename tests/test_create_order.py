import requests
import allure
from urls import Urls

@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    @allure.description("Проверка успешного создания заказа авторизованным пользователем")
    def test_create_order_with_auth_success(self, auth_token, get_available_ingredients):
        order_data = {
            "ingredients": get_available_ingredients
        }
        
        with allure.step("Отправка запроса на создание заказа с авторизацией"):
            response = requests.post(
                Urls.CREATE_ORDER,
                json=order_data,
                headers={"Authorization": auth_token}
            )

        with allure.step("Проверка статус кода 200"):
            assert response.status_code == 200
        
        data = response.json()
        order = data["order"]

        with allure.step("Проверка тела успешного ответа"):
            assert data["success"] == True
            assert "order" in data
            assert "number" in order
            assert data["name"] != ""

    @allure.title("Создание заказа без авторизации")
    @allure.description("Проверка ошибки при создании заказа неавторизованным пользователем")
    def test_create_order_without_auth_error(self, get_available_ingredients):
        order_data = {
            "ingredients": get_available_ingredients
        }
        
        with allure.step("Отправка запроса на создание заказа без авторизации"):
            response = requests.post(Urls.CREATE_ORDER, json=order_data)

        with allure.step("Проверка статус кода 401"):
            assert response.status_code == 401
        
        data = response.json()

        with allure.step("Проверка сообщения об ошибке"):
            assert data["success"] == False
            assert data["message"] == "You should be authorised"

    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Проверка ошибки при создании заказа с пустым списком ингредиентов")
    def test_create_order_empty_ingredients_error(self, auth_token):
        order_data = {
            "ingredients": []
        }
        
        with allure.step("Отправка запроса на создание заказа с пустым списком ингредиентов"):
            response = requests.post(
                Urls.CREATE_ORDER,
                json=order_data,
                headers={"Authorization": auth_token}
            )

        with allure.step("Проверка статус кода 400"):
            assert response.status_code == 400
        
        data = response.json()

        with allure.step("Проверка сообщения об ошибке"):
            assert data["success"] == False
            assert data["message"] == "Ingredient ids must be provided"

    @allure.title("Создание заказа с невалидным хешем ингредиента")
    @allure.description("Проверка ошибки сервера при передаче несуществующего хеша ингредиента")
    def test_create_order_invalid_hash_error(self, auth_token):
        order_data = {
            "ingredients": ["invalid_hash_12345"]
        }
        
        with allure.step("Отправка запроса на создание заказа с невалидным хешем"):
            response = requests.post(
                Urls.CREATE_ORDER,
                json=order_data,
                headers={"Authorization": auth_token}
            )

        with allure.step("Проверка статус кода 500"):
            assert response.status_code == 500