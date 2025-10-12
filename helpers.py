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
    elif response.status_code == 409:
        login, password, first_name = generate_courier_data()
        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        
        if response.status_code == 201:
            return login, password, first_name 
    return None
    
def login_courier(login, password):
    payload = {"login": login, "password": password}
    response = requests.post(f'{BASE_URL}/courier/login', data=payload)
    return response

def generate_order_data(color=None):
    order_data = {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "address": fake.address().replace('\n', ', '),
        "metroStation": fake.random_int(min=1, max=10),
        "phone": fake.phone_number(),
        "rentTime": fake.random_int(min=1, max=7),
        "deliveryDate": fake.date_between(start_date='today', end_date='+30d').isoformat(),
        "comment": fake.sentence()
    }
    
    if color is not None:
        if isinstance(color, list):
            order_data["color"] = color
        else:
            order_data["color"] = [color]
    
    return order_data

def create_order(color=None):
    payload = generate_order_data(color)
    response = requests.post(f'{BASE_URL}/orders', json=payload)
    return response

def get_orders_list():
    response = requests.get(f'{BASE_URL}/orders')
    return response

def create_courier_and_return_id():
    login, password, first_name = generate_courier_data()
    
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    
    response = requests.post(f'{BASE_URL}/courier', data=payload)
    
    if response.status_code == 201:
        login_response = login_courier(login, password)
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            return courier_id, login, password
    elif response.status_code == 409:
        login, password, first_name = generate_courier_data()
        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(f'{BASE_URL}/courier', data=payload)
        
        if response.status_code == 201:
            login_response = login_courier(login, password)
            if login_response.status_code == 200:
                courier_id = login_response.json()["id"]
                return courier_id, login, password
    
    return None

def delete_courier(courier_id):
    response = requests.delete(f'{BASE_URL}/courier/{courier_id}')
    return response

def accept_order(order_id, courier_id):
    response = requests.put(f'{BASE_URL}/orders/accept/{order_id}?courierId={courier_id}')
    return response

def get_order_by_track(track):
    response = requests.get(f'{BASE_URL}/orders/track', params={"t": track})
    return response

def generate_tracking_number():
    return fake.random_int(min=1000000, max=9999999)