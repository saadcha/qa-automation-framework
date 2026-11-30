def test_creer_une_reservation(client, booking_payload):
    response = client.create_booking(booking_payload)
    assert response.status_code == 200
    data = response.json()
    assert "bookingid" in data
    assert data["booking"]["firstname"] == "Saad"


def test_lire_une_reservation(client, booking_payload):
    booking_id = client.create_booking(booking_payload).json()["bookingid"]
    response = client.get_booking(booking_id)
    assert response.status_code == 200
    assert response.json()["lastname"] == "Chatiou"


def test_modifier_une_reservation(client, token, booking_payload):
    booking_id = client.create_booking(booking_payload).json()["bookingid"]
    booking_payload["firstname"] = "Ahmed"
    response = client.update_booking(booking_id, booking_payload, token)
    assert response.status_code == 200
    assert response.json()["firstname"] == "Ahmed"


def test_modifier_sans_authentification_refuse(client, booking_payload):
    booking_id = client.create_booking(booking_payload).json()["bookingid"]
    response = client.update_booking(booking_id, booking_payload)
    assert response.status_code == 403


def test_supprimer_une_reservation(client, token, booking_payload):
    booking_id = client.create_booking(booking_payload).json()["bookingid"]
    assert client.delete_booking(booking_id, token).status_code == 201
    assert client.get_booking(booking_id).status_code == 404