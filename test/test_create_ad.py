from utils.api_client import APIClient
from utils.test_data import VALID_LISTING


class TestCreateAd:

    def test_successful_create_ad(self, api_client: APIClient, auth_token: str):
        response = api_client.create_listing(
            auth_token,
            VALID_LISTING["name"],
            VALID_LISTING["description"],
            VALID_LISTING["price"],
            VALID_LISTING["category"],
            VALID_LISTING["city"],
            VALID_LISTING["condition"],
        )

        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert data["name"] == VALID_LISTING["name"]
        assert data["category"] == VALID_LISTING["category"]
        assert data["city"] == VALID_LISTING["city"]
        assert data["condition"] == VALID_LISTING["condition"]
        assert data["price"] == int(VALID_LISTING["price"])
