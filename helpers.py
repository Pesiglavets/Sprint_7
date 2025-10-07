import requests
from faker import Faker

fake = Faker()

BASE_URL = "https://qa-scooter.praktikum-services.ru/api/v1"

def generate_random_login():
    return fake.user_name()

def generate_random_password():
    return fake.password(length=10)

def generate_random_first_name():
    return fake.first_name()

def generate_courier_data():
    login = generate_random_login()
    password = generate_random_password()
    first_name = generate_random_first_name()
    
    return login, password, first_name

def register_new_courier():
    login, password, first_name = generate_courier_data()
    
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    
    response = requests.post(f'{BASE_URL}/courier', data=payload)
    
    if response.status_code == 201:
        return login, password, first_name
    else:
        return None
    
def login_courier(login, password):
    payload = {"login": login, "password": password}
    response = requests.post(f'{BASE_URL}/courier/login', data=payload)
    return response