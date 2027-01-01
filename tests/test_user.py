
from uuid import uuid4


def test_user_registration(client):
    email = f"akash_{uuid4().hex[:8]}@example.com"

    response = client.post(
        "/users/register",
        json={
            "name": "Akash",
            "email": email,
            "password": "Test@12345"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "User registered successfully"
    assert data["name"] == "Akash"
    assert data["email"] == email
    assert "user_id" in data


def test_duplicate_email_registration(client):
    email = f"duplicate_{uuid4().hex[:8]}@example.com"

    user_data = {
        "name": "Akash",
        "email": email,
        "password": "Test@12345"
    }

    first_response = client.post(
        "/users/register",
        json=user_data
    )

    second_response = client.post(
        "/users/register",
        json=user_data
    )

    assert first_response.status_code == 200
    assert second_response.status_code == 400
    assert second_response.json()["detail"] == "Email already registered"


def test_user_login(client):
    email = f"login_{uuid4().hex[:8]}@example.com"
    password = "Test@12345"

    client.post(
        "/users/register",
        json={
            "name": "Akash",
            "email": email,
            "password": password
        }
    )

    response = client.post(
        "/users/login",
        json={
            "email": email,
            "password": password
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Login successful"
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_user_profile(client):
    email = f"profile_{uuid4().hex[:8]}@example.com"
    password = "Test@12345"

    client.post(
        "/users/register",
        json={
            "name": "Akash",
            "email": email,
            "password": password
        }
    )

    login_response = client.post(
        "/users/login",
        json={
            "email": email,
            "password": password
        }
    )

    token = login_response.json()["access_token"]

    response = client.get(
        "/users/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "Akash"
    assert data["email"] == email
