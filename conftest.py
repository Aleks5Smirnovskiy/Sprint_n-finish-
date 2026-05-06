import pytest

from utils.api_client import APIClient
from utils.email_generator import generate_email
from utils.test_data import VALID_PASSWORD, VALID_NAME, VALID_LISTING


@pytest.fixture
def api_client() -> APIClient:
    return APIClient()


@pytest.fixture
def registered_user(api_client: APIClient) -> dict:
    email = generate_email()
    api_client.register(email, VALID_PASSWORD, VALID_NAME)
    return {"email": email, "password": VALID_PASSWORD}


@pytest.fixture
def auth_token(api_client: APIClient, registered_user: dict) -> str:
    response = api_client.login(registered_user["email"], registered_user["password"])
    return response.json()["token"]["access_token"]


@pytest.fixture
def created_ad(api_client: APIClient, auth_token: str) -> dict:
    response = api_client.create_listing(
        auth_token,
        VALID_LISTING["name"],
        VALID_LISTING["description"],
        VALID_LISTING["price"],
        VALID_LISTING["category"],
        VALID_LISTING["city"],
        VALID_LISTING["condition"],
    )
    return {"id": response.json()["id"], "token": auth_token}


@pytest.fixture
def another_auth_token(api_client: APIClient) -> str:
    email = generate_email()
    api_client.register(email, VALID_PASSWORD, VALID_NAME)
    response = api_client.login(email, VALID_PASSWORD)
    return response.json()["token"]["access_token"]
