from locust import HttpUser, task, between

PAYLOAD = {
    "firstname": "Saad",
    "lastname": "Chatiou",
    "totalprice": 500,
    "depositpaid": True,
    "bookingdates": {"checkin": "2026-12-01", "checkout": "2026-12-05"},
    "additionalneeds": "Breakfast",
}


class BookingUser(HttpUser):
    host = "https://restful-booker.herokuapp.com"
    wait_time = between(1, 3)

    def on_start(self):
        self.client.headers.update({"Accept": "application/json"})

    @task(3)
    def lister_reservations(self):
        self.client.get("/booking", name="GET /booking")

    @task(2)
    def creer_puis_lire(self):
        booking_id = None
        with self.client.post(
            "/booking", json=PAYLOAD, name="POST /booking", catch_response=True
        ) as response:
            if response.status_code == 200 and "bookingid" in response.text:
                booking_id = response.json()["bookingid"]
                response.success()
            else:
                response.failure(f"Création échouée : {response.status_code}")

        if booking_id:
            self.client.get(f"/booking/{booking_id}", name="GET /booking/[id]")