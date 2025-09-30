import requests
from utils.response_info import get_info_response, validate_schema


def test_get_single_user_ok(base_url, headers):
    response = requests.get(url = f'{base_url}/api/users/2')

    assert response.status_code == 200
    validate_schema(response.json(), "schemas/single_user.json")


def test_create_user_ok(base_url, headers):
    payload = {"name": "morpheus", "job": "leader"}
    response = requests.post(url = f'{base_url}/api/users', json = payload, headers=headers)

    assert response.status_code == 201
    validate_schema(response.json(), "schemas/user_created.json")
    assert response.json()["name"] == payload["name"]
    assert response.json()["job"] == payload["job"]


def test_update_user_ok(base_url, headers):
    payload = {"name": "morpheus", "job": "zion resident"}
    response = requests.put(url = f'{base_url}/api/users/2', json = payload, headers=headers)

    assert response.status_code == 200
    validate_schema(response.json(), "schemas/user_updated.json")
    assert response.json()["name"] == payload["name"]
    assert response.json()["job"] == payload["job"]


def test_delete_user_ok(base_url, headers):
    response = requests.delete(url = f'{base_url}/api/users/2', headers=headers)

    assert response.status_code == 204
    assert response.text == ""