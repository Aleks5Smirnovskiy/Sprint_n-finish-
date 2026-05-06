import requests

from utils.test_data import BASE_URL


class APIClient:

    def register(self, email: str, password: str, name: str) -> requests.Response:
        return requests.post(
            f"{BASE_URL}/signup",
            json={"email": email, "password": password, "name": name},
        )

    def login(self, email: str, password: str) -> requests.Response:
        return requests.post(
            f"{BASE_URL}/signin",
            json={"email": email, "password": password},
        )

    def create_listing(
        self,
        token: str,
        name: str,
        description: str,
        price: str,
        category: str,
        city: str,
        condition: str,
    ) -> requests.Response:
        return requests.post(
            f"{BASE_URL}/create-listing",
            files={
                "name": (None, name),
                "description": (None, description),
                "price": (None, price),
                "category": (None, category),
                "city": (None, city),
                "condition": (None, condition),
            },
            headers={"Authorization": f"Bearer {token}"},
        )

    def update_listing(
        self,
        token: str,
        listing_id: int,
        name: str,
        description: str,
        price: str,
        category: str,
        city: str,
        condition: str,
    ) -> requests.Response:
        return requests.patch(
            f"{BASE_URL}/update-offer/{listing_id}",
            files={
                "name": (None, name),
                "description": (None, description),
                "price": (None, price),
                "category": (None, category),
                "city": (None, city),
                "condition": (None, condition),
                "img1": (None, "null"),
                "img2": (None, "null"),
                "img3": (None, "null"),
            },
            headers={"Authorization": f"Bearer {token}"},
        )

    def delete_listing(self, token: str, listing_id: int) -> requests.Response:
        return requests.delete(
            f"{BASE_URL}/listings/{listing_id}",
            headers={"Authorization": f"Bearer {token}"},
        )
