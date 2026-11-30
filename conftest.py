import pytest
from api.booking_client import BookingClient
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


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


@pytest.fixture
def login_page(page):
    return LoginPage(page)


@pytest.fixture
def inventory_page(page):
    return InventoryPage(page)


@pytest.fixture
def checkout_page(page):
    return CheckoutPage(page)


@pytest.fixture
def logged_in(login_page, inventory_page):
    login_page.open()
    login_page.login("standard_user")
    inventory_page.expect_loaded()
    return inventory_page