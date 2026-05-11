import random
import string

def generate_random_string(length):
    """Генерирует случайную строку заданной длины из строчных букв"""
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def generate_unique_email():
    """Генерирует уникальный email"""
    first_name = "tratata"
    last_name = "tratata" 
    cohort = "42"
    random_digits = str(random.randint(1000, 9999))
    login = f"{first_name}_{last_name}_{cohort}_{random_digits}"
    domains = ["yandex.ru", "ya.ru", "gmail.com", "mail.ru"]
    domain = random.choice(domains)
    email = f"{login}@{domain}"
    return email
