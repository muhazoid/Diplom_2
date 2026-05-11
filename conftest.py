import pytest
import requests
import allure
from urls import Urls
from helpers import generate_unique_email, generate_random_string


@pytest.fixture
def generate_unique_user_data():
    """Генерирует данные уникального пользователя"""
    return {
        "email": generate_unique_email(),
        "password": generate_random_string(10),
        "name": f"TestUser_{generate_random_string(5)}"
    }

@pytest.fixture
def registered_user(generate_unique_user_data):
    """Создает зарегистрированного пользователя и возвращает его данные"""
    user_data = generate_unique_user_data
    
    with allure.step("Регистрация нового пользователя"):
        response = requests.post(Urls.CREATE_USER, json=user_data)
    
    data = response.json()
    
    user_info = {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "access_token": data.get("accessToken"),
        "refresh_token": data.get("refreshToken")
    }
    
    yield user_info
    
    with allure.step("Удаление пользователя после теста"):
        requests.delete(Urls.DELETE_USER, headers={"Authorization": user_info["access_token"]})

@pytest.fixture
def auth_token(registered_user):
    """Возвращает токен авторизации"""
    return registered_user["access_token"]

@pytest.fixture
def get_available_ingredients():
    """Получает актуальные ингредиенты с сервера"""
    with allure.step("Получение списка ингредиентов с сервера"):
        response = requests.get(Urls.GET_INGREDIENTS)
        data = response.json()
        ingredients = [item["_id"] for item in data["data"][:2]]
    
    return ingredients

@pytest.fixture
def created_user(generate_unique_user_data):
    """Создает пользователя и удаляет его после теста"""
    user_data = generate_unique_user_data
    
    with allure.step("Регистрация нового пользователя"):
        response = requests.post(Urls.CREATE_USER, json=user_data)
    
    data = response.json()
    
    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "access_token": data.get("accessToken"),
        "refresh_token": data.get("refreshToken"),
        "response": data
    }
    
    with allure.step("Удаление пользователя после теста"):
        requests.delete(Urls.DELETE_USER, headers={"Authorization": data.get("accessToken")})