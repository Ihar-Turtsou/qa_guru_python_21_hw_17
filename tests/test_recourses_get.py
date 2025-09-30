import requests
from utils.response_info import get_info_response, validate_schema


def test_get_list_users_ok(base_url, headers):
    response = requests.get(url = f'{base_url}/api/users', params={"page":2}, headers=headers)

    assert response.status_code == 200
    validate_schema(response.json(), "schemas/list_users.json")


def test_get_recourse_not_found(base_url, headers):
    response = requests.get(url = f'{base_url}/api/unknown/23', headers=headers)

    assert response.status_code == 404
