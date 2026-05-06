from utils.api_client import APIClient
from utils.email_generator import generate_email
from utils.test_data import VALID_PASSWORD, VALID_NAME


class TestRegistration:

    def test_successful_registration(self, api_client: APIClient):
        email = generate_email()
        response = api_client.register(email, VALID_PASSWORD, VALID_NAME)

        assert response.status_code == 201
        data = response.json()
        assert "user" in data
        assert data["user"]["email"] == email
        assert data["user"]["name"] == VALID_NAME
        assert "access_token" in data

    def test_duplicate_registration(self, api_client: APIClient, registered_user: dict):
        response = api_client.register(
            registered_user["email"], VALID_PASSWORD, VALID_NAME
        )

        assert response.status_code == 400
        data = response.json()
        assert data["message"] == "Почта уже используется"
