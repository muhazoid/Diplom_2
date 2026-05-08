import requests
import allure
from urls import Urls

@allure.feature("Авторизация пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    @allure.description("Проверка успешной авторизации с корректными данными")
    def test_login_valid_credentials_success(self, registered_user):
        login_data = {
            "email": registered_user["email"],
            "password": registered_user["password"]
        }
        
        with allure.step("Отправка запроса на авторизацию"):
            response = requests.post(Urls.LOGIN, json=login_data)

        with allure.step("Проверка статус кода 200"):
            assert response.status_code == 200
        
        data = response.json()
        user = data["user"]

        with allure.step("Проверка тела успешного ответа"):
            assert data["success"] == True
            assert "accessToken" in data
            assert "refreshToken" in data
        
        with allure.step("Проверка email авторизованного пользователя"):
            assert user["email"] == registered_user["email"]

    @allure.title("Вход с неверным паролем")
    @allure.description("Проверка ошибки авторизации при неверном пароле")
    def test_login_with_wrong_password_error(self, registered_user):
        login_data = {
            "email": registered_user["email"],
            "password": "wrong_password_12345"
        }
        
        with allure.step("Отправка запроса на авторизацию с неверным паролем"):
            response = requests.post(Urls.LOGIN, json=login_data)

        with allure.step("Проверка статус кода 401"):
            assert response.status_code == 401
        
        data = response.json()

        with allure.step("Проверка сообщения об ошибке"):
            assert data["success"] == False
            assert data["message"] == "email or password are incorrect"

    @allure.title("Вход с неверным email")
    @allure.description("Проверка ошибки авторизации при несуществующем email")
    def test_login_with_wrong_email_error(self):
        login_data = {
            "email": "nonexistent_user_123@yandex.ru",
            "password": "some_password_123"
        }
        
        with allure.step("Отправка запроса на авторизацию с несуществующим email"):
            response = requests.post(Urls.LOGIN, json=login_data)

        with allure.step("Проверка статус кода 401"):
            assert response.status_code == 401
        
        data = response.json()

        with allure.step("Проверка сообщения об ошибке"):
            assert data["success"] == False
            assert data["message"] == "email or password are incorrect"