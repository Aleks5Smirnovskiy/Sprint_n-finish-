from utils.api_client import APIClient


class TestAuthorization:

    def test_successful_login(self, api_client: APIClient, registered_user: dict):
        response = api_client.login(
            registered_user["email"], registered_user["password"]
        )

        assert response.status_code == 201
        data = response.json()
        assert "user" in data
        assert data["user"]["email"] == registered_user["email"]
        assert "token" in data
        assert "access_token" in data["token"]
