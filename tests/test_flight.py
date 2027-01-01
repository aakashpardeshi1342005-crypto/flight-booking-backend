def create_test_flight(client, admin_headers):
    response = client.post(
        "/flights/",
        headers=admin_headers,
        json={
            "flight_name": "Indigo 6E",
            "destination": "Mumbai",
            "price": 5000,
            "available_seats": 100
        }
    )

    assert response.status_code == 200
    return response.json()["flight_id"]


def test_create_flight(client, admin_headers):
    flight_id = create_test_flight(client, admin_headers)
    assert flight_id is not None


def test_get_all_flights(client, admin_headers):
    flight_id = create_test_flight(client, admin_headers)

    response = client.get("/flights/")
    assert response.status_code == 200

    flights = response.json()
    assert any(flight["id"] == flight_id for flight in flights)


def test_get_flight_by_id(client, admin_headers):
    flight_id = create_test_flight(client, admin_headers)

    response = client.get(f"/flights/{flight_id}")
    assert response.status_code == 200
    assert response.json()["id"] == flight_id
    assert response.json()["destination"] == "Mumbai"


def test_search_flights(client, admin_headers):
    flight_id = create_test_flight(client, admin_headers)

    response = client.get(
        "/flights/search",
        params={"destination": "Mumbai"}
    )

    assert response.status_code == 200
    data = response.json()

    assert data["total_flights"] >= 1
    assert any(
        flight["id"] == flight_id
        for flight in data["flights"]
    )


def test_update_flight(client, admin_headers):
    flight_id = create_test_flight(client, admin_headers)

    response = client.put(
        f"/flights/{flight_id}",
        headers=admin_headers,
        json={
            "flight_name": "Air India",
            "destination": "Delhi",
            "price": 7000,
            "available_seats": 80
        }
    )

    assert response.status_code == 200
    assert response.json()["flight"]["flight_name"] == "Air India"


def test_patch_flight(client, admin_headers):
    flight_id = create_test_flight(client, admin_headers)

    response = client.patch(
        f"/flights/{flight_id}",
        headers=admin_headers,
        json={"price": 6000}
    )

    assert response.status_code == 200
    assert response.json()["flight"]["price"] == 6000


def test_delete_flight(client, admin_headers):
    flight_id = create_test_flight(client, admin_headers)

    response = client.delete(
        f"/flights/{flight_id}",
        headers=admin_headers
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Flight deleted successfully"

    get_response = client.get(f"/flights/{flight_id}")
    assert get_response.status_code == 404