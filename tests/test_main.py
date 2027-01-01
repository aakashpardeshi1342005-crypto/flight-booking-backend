



def test_application_starts(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200


def test_get_flights(client):
    response = client.get("/flights/")
    assert response.status_code == 200


def test_get_flight_not_found(client):
    response = client.get("/flights/999999")
    assert response.status_code == 404


def test_price_calculation():
    price_per_seat = 5000
    seats = 2

    total_price = price_per_seat * seats

    assert total_price == 10000
