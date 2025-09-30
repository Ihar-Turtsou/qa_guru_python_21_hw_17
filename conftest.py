import pytest

BASE_URL = "https://reqres.in"
HEADERS = {"x-api-key": "reqres-free-v1"}

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture(scope="session")
def headers():
    return HEADERS