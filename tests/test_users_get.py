import json
import requests
from utils.response_info import get_info_response

BASE_URL = "https://reqres.in"

def test_get_singl_user_ok():
    response = requests.get(url = f'{BASE_URL}/api/users/2')
    get_info_response(response)
    assert response.status_code == 200

def test_get_list_users_ok():
    response = requests.get(url = f'{BASE_URL}/api/users', params={"page":2})

    # get_info_response(response)

    assert response.status_code == 200


# python -m pytest -s