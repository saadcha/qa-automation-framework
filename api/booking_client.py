import requests

BASE_URL = "https://restful-booker.herokuapp.com"


class BookingClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update(
            {"Content-Type": "application/json", "Accept": "application/json"}
        )

    def get_token(self, username="admin", password="password123"):
        return self.session.post(
            f"{BASE_URL}/auth", json={"username": username, "password": password}
        )

    def create_booking(self, payload):
        return self.session.post(f"{BASE_URL}/booking", json=payload)

    def get_booking(self, booking_id):
        return self.session.get(f"{BASE_URL}/booking/{booking_id}")

    def update_booking(self, booking_id, payload, token=None):
        headers = {"Cookie": f"token={token}"} if token else {}
        return self.session.put(
            f"{BASE_URL}/booking/{booking_id}", json=payload, headers=headers
        )

    def delete_booking(self, booking_id, token=None):
        headers = {"Cookie": f"token={token}"} if token else {}
        return self.session.delete(f"{BASE_URL}/booking/{booking_id}", headers=headers)