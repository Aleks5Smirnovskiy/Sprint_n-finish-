from utils.api_client import APIClient
from utils.test_data import UPDATED_LISTING


class TestEditAd:

    def test_successful_edit_ad(self, api_client: APIClient, created_ad: dict):
        response = api_client.update_listing(
            created_ad["token"],
            created_ad["id"],
            UPDATED_LISTING["name"],
            UPDATED_LISTING["description"],
            UPDATED_LISTING["price"],
            UPDATED_LISTING["category"],
            UPDATED_LISTING["city"],
            UPDATED_LISTING["condition"],
        )

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == created_ad["id"]
        assert data["name"] == UPDATED_LISTING["name"]
        assert data["category"] == UPDATED_LISTING["category"]
        assert data["price"] == int(UPDATED_LISTING["price"])

    def test_edit_ad_by_non_owner(
        self,
        api_client: APIClient,
        created_ad: dict,
        another_auth_token: str,
    ):
        response = api_client.update_listing(
            another_auth_token,
            created_ad["id"],
            UPDATED_LISTING["name"],
            UPDATED_LISTING["description"],
            UPDATED_LISTING["price"],
            UPDATED_LISTING["category"],
            UPDATED_LISTING["city"],
            UPDATED_LISTING["condition"],
        )

        assert response.status_code == 401
        data = response.json()
        assert "message" in data
