# Flight Booking Backend API

A RESTful backend application built using FastAPI and PostgreSQL to manage users, flights, bookings, and reservations.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- JWT Authentication
- Docker
- Pytest
- Alembic
- pg8000

## Features

- User registration and login
- JWT-based authentication
- Role-based access control (RBAC)
- Flight creation and management
- Flight booking and cancellation
- Seat availability management
- Automatic seat restoration after cancellation
- PostgreSQL database integration
- SQLAlchemy ORM
- Automated API testing
- Dockerized application
- API documentation using Swagger UI

## Project Structure

```text
flight_booking/
├── app/
├── tests/
├── Dockerfile
├── requirements.txt
├── .dockerignore
├── create_admin.py
└── test_concurrency.py
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/aakashpardeshi1342005-crypto/flight-booking-backend.git
cd flight-booking-backend
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Configure the required environment variables for your database connection and JWT authentication.

Keep your actual `.env` files, database passwords, and secret keys private. Never commit credentials to GitHub.

## Run the Application

```bash
uvicorn app.main:app --reload
```

## API Documentation

After starting the application, open:

**Swagger UI:**  
http://localhost:8000/docs

**ReDoc:**  
http://localhost:8000/redoc

## Run Tests

```bash
python -m pytest tests -v
```

## Docker Setup

Configure the required variables in your local `.env.docker` file.

Build and start the application:

```bash
docker compose --env-file .env.docker up --build -d
```

Check running containers:

```bash
docker compose --env-file .env.docker ps
```

Stop containers:

```bash
docker compose --env-file .env.docker down
```

## Authentication and Authorization

The API uses JWT-based authentication to protect endpoints and role-based access control to manage administrative operations.

## Author

**Aakash Pardeshi**

GitHub: [aakashpardeshi1342005-crypto](https://github.com/aakashpardeshi1342005-crypto)

**Repository:** [Flight Booking Backend API](https://github.com/aakashpardeshi1342005-crypto/flight-booking-backend)

---

*Built to practice REST API development, authentication, database management, automated testing, and containerization.*
## Demo Admin Credentials

Use the following credentials to test the Admin functionality.

**Live API Documentation:**  
https://flight-booking-backend-cc6e.onrender.com/docs

**Admin Login Endpoint:**  
`POST /users/login`

**Demo Admin Email:**  
`[admin@gmail.com]`

**Demo Admin Password:**  
`[Admin@12345]`

### Admin Features
- Create new flights
- Update existing flights
- Delete flights
- Access protected Admin APIs

**Note:** These credentials are for demonstration purposes only. Please do not use them for real transactions.
