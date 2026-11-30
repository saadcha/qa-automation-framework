import pytest
from api.booking_client import BookingClient


@pytest.fixture
def client():
    return BookingClient()


@pytest.fixture
def token(client):
    return client.get_token().json()["token"]


@pytest.fixture
def booking_payload():
    return {
        "firstname": "Saad",
        "lastname": "Chatiou",
        "totalprice": 500,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-12-01", "checkout": "2026-12-05"},
        "additionalneeds": "Breakfast",
    }