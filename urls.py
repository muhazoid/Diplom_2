class Urls:
    BASE_URL = "https://stellarburgers.education-services.ru/api"
    
    # Эндпоинты для работы с пользователем
    CREATE_USER = f"{BASE_URL}/auth/register"
    LOGIN = f"{BASE_URL}/auth/login"
    LOGOUT = f"{BASE_URL}/auth/logout"
    
    DELETE_USER = f"{BASE_URL}/auth/user"
    UPDATE_USER = f"{BASE_URL}/auth/user"
    GET_USER = f"{BASE_URL}/auth/user"
    REFRESH_TOKEN = f"{BASE_URL}/auth/token"
    
    # Эндпоинты для работы с заказами
    CREATE_ORDER = f"{BASE_URL}/orders"
    GET_ORDERS = f"{BASE_URL}/orders"
    GET_ALL_ORDERS = f"{BASE_URL}/orders/all"
    
    # Эндпоинты для работы с ингредиентами
    GET_INGREDIENTS = f"{BASE_URL}/ingredients"
    
    # Эндпоинты для восстановления пароля
    PASSWORD_RESET = f"{BASE_URL}/password-reset"
    PASSWORD_RESET_CONFIRM = f"{BASE_URL}/password-reset/reset"