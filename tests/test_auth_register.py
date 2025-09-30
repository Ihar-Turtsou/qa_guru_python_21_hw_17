import requests
from utils.response_info import get_info_response, validate_schema


def test_register_user_ok(base_url, headers):
    payload = {"email": "eve.holt@reqres.in", "password": "pistol"}
    response = requests.post(url = f'{base_url}/api/register', json = payload, headers=headers)
    body = response.json()

    assert response.status_code == 200
    validate_schema(response.json(), "schemas/user_registered.json")
    assert isinstance(body["id"], int)
    assert body["id"] > 0
    assert isinstance(body["token"], str)
    assert len(body["token"]) >= 6

def test_register_user_error(base_url, headers):
    payload = {"email": "sydney@fife"}
    response = requests.post(url = f'{base_url}/api/register', json = payload, headers=headers)

    assert response.status_code == 400
    validate_schema(response.json(), "schemas/user_registered_error.json")
