
from uuid import uuid4


def create_user_and_get_token(client):
    email = f"booking_{uuid4().hex[:8]}@example.com"
    password = "Test@12345"

    register_response = client.post(
        "/users/register",
        json={
            "name": "Akash",
            "email": email,
            "password": password
        }
    )

    assert register_response.status_code == 200

    login_response = client.post(
        "/users/login",
        json={
            "email": email,
            "password": password
        }
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


# Admin creates the flight
def create_flight(client, admin_headers, seats=100):
    response = client.post(
        "/flights/",
        headers=admin_headers,
        json={
            "flight_name": "Indigo 6E",
            "destination": "Mumbai",
            "price": 5000,
            "available_seats": seats
        }
    )

    assert response.status_code == 200

    return response.json()["flight_id"]


def test_create_booking(client, admin_headers):
    headers = create_user_and_get_token(client)
    flight_id = create_flight(client, admin_headers)

    response = client.post(
        "/bookings/",
        headers=headers,
        json={
            "flight_id": flight_id,
            "seats_booked": 2
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Booking successful"
    assert data["flight"] == "Indigo 6E"
    assert data["seats_booked"] == 2
    assert data["total_price"] == 10000


def test_booking_insufficient_seats(client, admin_headers):
    headers = create_user_and_get_token(client)
    flight_id = create_flight(client, admin_headers, seats=1)

    response = client.post(
        "/bookings/",
        headers=headers,
        json={
            "flight_id": flight_id,
            "seats_booked": 2
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Not enough seats available"


def test_booking_invalid_flight(client):
    headers = create_user_and_get_token(client)

    response = client.post(
        "/bookings/",
        headers=headers,
        json={
            "flight_id": 999999999,
            "seats_booked": 1
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Flight not found"


def test_get_my_bookings(client, admin_headers):
    headers = create_user_and_get_token(client)
    flight_id = create_flight(client, admin_headers)

    booking_response = client.post(
        "/bookings/",
        headers=headers,
        json={
            "flight_id": flight_id,
            "seats_booked": 2
        }
    )

    booking_id = booking_response.json()["booking_id"]

    response = client.get(
        "/bookings/my-bookings",
        headers=headers
    )

    assert response.status_code == 200

    bookings = response.json()

    assert any(
        booking["id"] == booking_id
        for booking in bookings
    )


def test_get_booking_by_id(client, admin_headers):
    headers = create_user_and_get_token(client)
    flight_id = create_flight(client, admin_headers)

    booking_response = client.post(
        "/bookings/",
        headers=headers,
        json={
            "flight_id": flight_id,
            "seats_booked": 2
        }
    )

    booking_id = booking_response.json()["booking_id"]

    response = client.get(
        f"/bookings/{booking_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["id"] == booking_id


def test_cancel_booking_and_restore_seats(client, admin_headers):
    headers = create_user_and_get_token(client)
    flight_id = create_flight(client, admin_headers, seats=10)

    booking_response = client.post(
        "/bookings/",
        headers=headers,
        json={
            "flight_id": flight_id,
            "seats_booked": 3
        }
    )

    booking_id = booking_response.json()["booking_id"]

    flight_response = client.get(
        f"/flights/{flight_id}"
    )

    assert flight_response.json()["available_seats"] == 7

    cancel_response = client.delete(
        f"/bookings/{booking_id}",
        headers=headers
    )

    assert cancel_response.status_code == 200
    assert cancel_response.json()["status"] == "cancelled"
    assert cancel_response.json()["restored_seats"] == 3

    flight_response = client.get(
        f"/flights/{flight_id}"
    )

    assert flight_response.json()["available_seats"] == 10


def test_cancel_booking_twice(client, admin_headers):
    headers = create_user_and_get_token(client)
    flight_id = create_flight(client, admin_headers)

    booking_response = client.post(
        "/bookings/",
        headers=headers,
        json={
            "flight_id": flight_id,
            "seats_booked": 1
        }
    )

    booking_id = booking_response.json()["booking_id"]

    first_cancel = client.delete(
        f"/bookings/{booking_id}",
        headers=headers
    )

    second_cancel = client.delete(
        f"/bookings/{booking_id}",
        headers=headers
    )

    assert first_cancel.status_code == 200
    assert second_cancel.status_code == 400
    assert second_cancel.json()["detail"] == "Booking already cancelled"
