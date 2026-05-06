from utils.api_client import APIClient


class TestDeleteAd:

    def test_successful_delete_ad(self, api_client: APIClient, created_ad: dict):
        response = api_client.delete_listing(created_ad["token"], created_ad["id"])

        assert response.status_code == 200
        data = response.json()
        assert data["message"] == "Объявление удалено успешно"
