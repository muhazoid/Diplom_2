import requests
import pytest
import allure
from urls import Urls

@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    @allure.description("Проверка успешной регистрации нового пользователя с уникальными данными")
    def test_create_user_valid_data_success(self, generate_unique_user_data):
        user_data = generate_unique_user_data
        
        with allure.step("Отправка запроса на регистрацию"):
            response = requests.post(Urls.CREATE_USER, json=user_data)

        with allure.step("Проверка статус кода 200"):
            assert response.status_code == 200
        
        data = response.json()
        created_user = data["user"]

        with allure.step("Проверка тела успешного ответа"):
            assert data["success"] == True
            assert "accessToken" in data
            assert "refreshToken" in data
        
        with allure.step("Проверка соответствия данных созданного пользователя"):
            assert created_user["email"] == user_data["email"]
            assert created_user["name"] == user_data["name"]
        
        with allure.step("Удаление созданного пользователя"):
            requests.delete(Urls.DELETE_USER, headers={"Authorization": data["accessToken"]})

    @allure.title("Создание уже существующего пользователя")
    @allure.description("Проверка ошибки при попытке создать пользователя с уже занятым email")
    def test_create_user_duplicate_email_error(self, registered_user):
        existing_user = {
            "email": registered_user["email"],
            "password": registered_user["password"],
            "name": registered_user["name"]
        }
        
        with allure.step("Отправка запроса на регистрацию с данными существующего пользователя"):
            response = requests.post(Urls.CREATE_USER, json=existing_user)

        with allure.step("Проверка статус кода 403"):
            assert response.status_code == 403
        
        data = response.json()

        with allure.step("Проверка сообщения об ошибке"):
            assert data["success"] == False
            assert data["message"] == "User already exists"

    @allure.title("Создание пользователя без обязательного поля: {missing_field}")
    @allure.description("Проверка ошибки при отсутствии одного из обязательных полей")
    @pytest.mark.parametrize("missing_field,expected_message", [
        ("email", "Email, password and name are required fields"),
        ("password", "Email, password and name are required fields"),
        ("name", "Email, password and name are required fields")
    ])
    def test_create_user_missing_field_error(self, missing_field, expected_message):
        user_data = {
            "email": "test_user@yandex.ru",
            "password": "secure_password_123",
            "name": "TestUser"
        }
        
        del user_data[missing_field]
        
        with allure.step(f"Отправка запроса на регистрацию без поля: {missing_field}"):
            response = requests.post(Urls.CREATE_USER, json=user_data)

        with allure.step("Проверка статус кода 403"):
            assert response.status_code == 403
        
        data = response.json()

        with allure.step("Проверка сообщения об ошибке"):
            assert data["success"] == False
            assert data["message"] == expected_message